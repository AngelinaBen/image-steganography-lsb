import os
import numpy as np
from PIL import Image,ImageFilter

JPEG_QUALITIES = [90, 75, 50, 30]
RESIZE_FACTORS = [0.75, 0.50, 0.25]
CROP_PERCENTAGES = [5, 10, 20]
NOISE_LEVELS = [5, 15, 30]
BLUR_RADII = [1, 2, 3]

def load_image(image_path):
    return Image.open(image_path).convert("RGB")

def jpeg_compression(image,output_dir):
    for quality in JPEG_QUALITIES:
        output_path=os.path.join(
           output_dir, f"jpeg_quality_{quality}.jpg" 
        )
        image.save(output_path,"JPEG",quality=quality)
        print("Saved:",output_path)

def resize_image(image,output_dir):
    width,height=image.size
    for factor in RESIZE_FACTORS:
        new_width=int(width*factor)
        new_height=int(height*factor)
        resized=image.resize(
            (new_width,new_height),
            Image.Resampling.LANCZOS
        )
        output_path=os.path.join(
            output_dir, f"resize_{int(factor*100)}.png"
        )
        resized.save(output_path)
        print("Saved:",output_path)