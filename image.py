import os
import requests
from realesrgan import RealESRGANer
from gfpgan import GFPGANer
import cv2

# Auto-download function
def download_file(url, filename):
    if not os.path.exists(filename):
        print(f"Downloading {filename}...")
        response = requests.get(url, stream=True)
        with open(filename, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print("Download complete!")
    else:
        print(f"{filename} already exists, skipping download.")

# URLs for pretrained models (GFPGAN + RealESRGAN)
gfpgan_url = "https://github.com/TencentARC/GFPGAN/releases/download/v1.3.8/GFPGANv1.4.pth"
realesrgan_url = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.3.0/RealESRGAN_x4plus.pth"

# Auto-download models
download_file(gfpgan_url, "GFPGANv1.4.pth")
download_file(realesrgan_url, "RealESRGAN_x4plus.pth")

# Load Real-ESRGAN
upsampler = RealESRGANer(
    model_path="RealESRGAN_x4plus.pth",
    scale=4,
    model=None,
    tile=0,
    tile_pad=10,
    pre_pad=0,
    half=True
)

# Load GFPGAN (face restorer)
restorer = GFPGANer(
    model_path="GFPGANv1.4.pth",
    upscale=4,
    arch='clean',
    channel_multiplier=2,
    bg_upsampler=upsampler
)

# Input/Output
img = cv2.imread("input.jpg", cv2.IMREAD_COLOR)
cropped_faces, restored_img, restored_faces = restorer.enhance(img, has_aligned=False, only_center_face=False, paste_back=True)

cv2.imwrite("restored.jpg", restored_img)
print("Image polished successfully -> saved as restored.jpg")
