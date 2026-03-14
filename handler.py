"""
RunPod Serverless Background Removal Handler.

Supports BiRefNet (MIT) and RMBG-2.0 (CC non-commercial).
Select engine via BG_ENGINE env var.
"""

import base64
import io
import os

import runpod
from PIL import Image

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
BG_ENGINE = os.environ.get("BG_ENGINE", "birefnet")
BIREFNET_VARIANT = os.environ.get("BIREFNET_VARIANT", "birefnet")

# ---------------------------------------------------------------------------
# Load engine at startup
# ---------------------------------------------------------------------------
print("=" * 60)
print(f"Background Removal Worker — Loading engine: {BG_ENGINE}")
print("=" * 60)

if BG_ENGINE in ("birefnet", "birefnet-lite", "birefnet-hr"):
    from engines.birefnet_engine import BiRefNetEngine
    engine = BiRefNetEngine(variant=BG_ENGINE)
elif BG_ENGINE == "rmbg":
    from engines.rmbg_engine import RMBGEngine
    engine = RMBGEngine()
else:
    raise ValueError(f"Unknown BG_ENGINE: {BG_ENGINE}. Use 'birefnet', 'birefnet-lite', 'birefnet-hr', or 'rmbg'.")


# ---------------------------------------------------------------------------
# Handler
# ---------------------------------------------------------------------------
def handler(job):
    """
    Input:
    {
        "image": "<base64 encoded image (JPEG/PNG)>"
    }

    Output:
    {
        "image": "<base64 PNG with transparent background>"
    }
    """
    job_input = job["input"]

    image_b64 = job_input.get("image", "")
    if not image_b64:
        return {"error": "Missing 'image' field (base64 encoded image)"}

    try:
        image = Image.open(io.BytesIO(base64.b64decode(image_b64))).convert("RGB")
    except Exception as e:
        return {"error": f"Invalid image data: {e}"}

    try:
        result = engine.remove_background(image)
    except Exception as e:
        return {"error": f"Background removal failed: {e}"}

    buf = io.BytesIO()
    result.save(buf, format="PNG")
    output_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    return {
        "image": output_b64,
        "format": "png",
        "width": result.width,
        "height": result.height,
        "engine": BG_ENGINE,
    }


runpod.serverless.start({"handler": handler})
