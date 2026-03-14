# Background Removal RunPod Worker

RunPod Serverless worker for AI background removal:

- **BiRefNet** — 220M params, MIT license, commercial-friendly. ~17 FPS at 1024x1024.
- **BiRefNet Lite** — 44M params, 4x faster, minimal VRAM.
- **RMBG-2.0** — BRIA AI, best quality, CC non-commercial license.

## Input / Output

### Input
```json
{
  "input": {
    "image": "<base64 encoded JPEG or PNG>"
  }
}
```

### Output
```json
{
  "image": "<base64 PNG with transparent background>",
  "format": "png",
  "width": 1920,
  "height": 1080,
  "engine": "birefnet"
}
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `BG_ENGINE` | `birefnet` | Engine: `birefnet`, `birefnet-lite`, `birefnet-hr`, `rmbg` |

## License

- BiRefNet: MIT
- RMBG-2.0: CC non-commercial (commercial use requires BRIA license)
