"""BiRefNet engine — high-quality background removal. MIT license."""

import io

import torch
from PIL import Image
from torchvision import transforms
from transformers import AutoModelForImageSegmentation

MODELS = {
    "birefnet": "ZhengPeng7/BiRefNet",
    "birefnet-lite": "ZhengPeng7/BiRefNet_lite",
    "birefnet-hr": "ZhengPeng7/BiRefNet-HR",
}

IMAGE_SIZE = (1024, 1024)

TRANSFORM = transforms.Compose([
    transforms.Resize(IMAGE_SIZE),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])


class BiRefNetEngine:
    def __init__(self, variant: str = "birefnet"):
        model_id = MODELS.get(variant, MODELS["birefnet"])
        print(f"Loading BiRefNet ({model_id})...")
        self.model = AutoModelForImageSegmentation.from_pretrained(
            model_id, trust_remote_code=True
        ).eval().to("cuda").half()
        torch.set_float32_matmul_precision("high")
        print("BiRefNet ready.")

    def remove_background(self, image: Image.Image) -> Image.Image:
        input_tensor = TRANSFORM(image).unsqueeze(0).to("cuda").half()

        with torch.no_grad():
            preds = self.model(input_tensor)[-1].sigmoid().cpu()

        pred = preds[0].squeeze()
        mask = transforms.ToPILImage()(pred).resize(image.size)
        image = image.convert("RGBA")
        image.putalpha(mask)
        return image
