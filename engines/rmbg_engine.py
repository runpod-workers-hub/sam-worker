"""RMBG-2.0 engine — BRIA AI background removal. Best quality. CC non-commercial license."""

import torch
from PIL import Image
from torchvision import transforms
from transformers import AutoModelForImageSegmentation

IMAGE_SIZE = (1024, 1024)

TRANSFORM = transforms.Compose([
    transforms.Resize(IMAGE_SIZE),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])


class RMBGEngine:
    def __init__(self):
        print("Loading RMBG-2.0...")
        self.model = AutoModelForImageSegmentation.from_pretrained(
            "briaai/RMBG-2.0", trust_remote_code=True
        ).eval().to("cuda")
        print("RMBG-2.0 ready.")

    def remove_background(self, image: Image.Image) -> Image.Image:
        input_tensor = TRANSFORM(image).unsqueeze(0).to("cuda")

        with torch.no_grad():
            preds = self.model(input_tensor)[-1].sigmoid().cpu()

        pred = preds[0].squeeze()
        mask = transforms.ToPILImage()(pred).resize(image.size)
        image = image.convert("RGBA")
        image.putalpha(mask)
        return image
