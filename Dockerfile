# =============================================================================
# Background Removal Worker — BiRefNet / RMBG-2.0 on RunPod Serverless
# =============================================================================
FROM nvidia/cuda:12.4.1-runtime-ubuntu22.04

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip python3-dev \
    && rm -rf /var/lib/apt/lists/* \
    && ln -sf /usr/bin/python3 /usr/bin/python

WORKDIR /app

RUN pip install --no-cache-dir \
    torch torchvision --index-url https://download.pytorch.org/whl/cu124

RUN pip install --no-cache-dir \
    transformers pillow kornia runpod>=1.7.0

COPY engines/ engines/
COPY handler.py .

ENV PYTHONUNBUFFERED=1
ENV BG_ENGINE="birefnet"

CMD ["python3", "-u", "handler.py"]
