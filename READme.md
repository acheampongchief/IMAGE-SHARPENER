
# Image Sharpener USING RealESRGAN_x4.pth (or RealESRGAN_x4plus.pth) AND GFPGANv1.4.pth

A simple tool for sharpening images using Python and scikit-image.

## Features


## Installation Notes
Notes

You’ll need two model weights (the AI brains):

RealESRGAN_x4.pth (or RealESRGAN_x4plus.pth)

GFPGANv1.4.pth 

Place them in the same folder as your script.

If you don’t want to download .pth files manually, the script auto-downloads when they are not found to be locally installed in your PC.
Without the .pth files; you will need to install the pth files that is the brain of the models Real ESRGAN and the GFPGAN

NOTE:
YOU WILL ALSO NEED TO INSTALL THE FOLLOWING DEPENDENCIES;
FIRST YOU WILL NEED TO UPDATE YOUR PIP SINCE  IT GENRATE ERRORS FROM THE METADAT THAT IS SUPPOSED TO BE GENRATED ABOUT THE PTH FILES.

"python -m pip install --upgrade pip setuptools wheel
"
'''
pip install pillow numpy requests scikit-image
pip install git+https://github.com/xinntao/Real-ESRGAN.git
pip install git+https://github.com/TencentARC/GFPGAN.git
'''
THE GOOD NEWS IS THAT THE SCRIPT AUTO DOWNLOADS THE PTH FILES AND DOES THE MAGIC FOR YOU!!!
# Image Sharpener & Face Restoration

This project uses Real-ESRGAN and GFPGAN to automatically enhance and restore images, especially faces. It downloads pretrained models if not present, loads them, and processes an input image to produce a polished output.

## Features
- **Automatic Model Download:** Downloads GFPGAN and Real-ESRGAN models if missing.
- **Image Upscaling:** Uses Real-ESRGAN for high-quality upscaling.
- **Face Restoration:** Uses GFPGAN for face enhancement and restoration.
- **Easy Input/Output:** Reads `input.jpg` and saves the result as `restored.jpg`.

## Requirements
- Python 3.7+
- Packages: `requests`, `realesrgan`, `gfpgan`, `opencv-python`

Install dependencies:
```powershell
pip install requests realesrgan gfpgan opencv-python
```

## Usage
1. Place your image as `input.jpg` in the project folder.
2. Run the script:
	```powershell
	python image.py
	```
3. The enhanced image will be saved as `restored.jpg`.

## How It Works
- Downloads model weights if not present.
- Loads Real-ESRGAN for upscaling and GFPGAN for face restoration.
- Processes the input image, restores faces, and saves the result.

## References
- [GFPGAN](https://github.com/TencentARC/GFPGAN)
- [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)

## License
See the respective model repositories for license details.

## Usage

1. Place your image in the project directory.
2. Run the script:

```bash
python sharpener.py input.jpg output.jpg
```

## Example

```python
from skimage import io, filters

image = io.imread('input.jpg')
sharpened = filters.unsharp_mask(image, radius=1, amount=1)
io.imsave('output.jpg', sharpened)
```

## Requirements

- Python 3.x
- scikit-image

## License

MIT License

## Author

CHIEF YAW ACHEAMPONG