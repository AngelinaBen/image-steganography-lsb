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


def crop_image(image,output_dir):
    width, height=image.size
    for percentage in CROP_PERCENTAGES:
        crop_x=int(width*percentage/100)
        crop_y=int(height*percentage/100)

        cropped =image.crop((
            crop_x,
            crop_y,
            width-crop_x,
            height-crop_y
        ))
        path=os.path.join(
        output_dir, f"crop_{percentage}.png"
        )

        cropped.save(path)
        print("Saved:",path)


def add_gaussian_noise(image,output_dir):
    original =np.array(image).astype(np.float32)
    for sigma in NOISE_LEVELS:
        noise=np.random.normal(
            0,sigma,original.shape
        )
        noisy=np.clip(
            original+noise, 0, 255
        ).astype(np.uint8)

        path=os.path.join(
            output_dir, f"noise_{sigma}.png"
        )
        Image.fromarray(noisy).save(path)
        print("Saved:",path)

def apply_gaussian_blur(image,output_dir):
    for radius in BLUR_RADII:
        blurred=image.filter(
            ImageFilter.GaussianBlur(radius=radius)
        )
        path=os.path.join(
            output_dir, f"blur_{radius}.png"
        )
        blurred.save(path)
        print("Saved:",path)

def degrade_image(image_path):
    if not os.path.isfile(image_path):
        raise FileNotFoundError("Image not found")
    image=load_image(image_path)

    output_dir="degraded_images"
    os.makedirs(output_dir, exist_ok=True)

    print("\nStarting image degradation...\n")

    jpeg_compression(image, output_dir)
    resize_image(image, output_dir)
    crop_image(image, output_dir)
    add_gaussian_noise(image, output_dir)
    apply_gaussian_blur(image, output_dir)

    print("\nAll degradation techniques completed!")
    print("Output folder:", output_dir)

if __name__=="__main__":
    image_path = input(
        "Enter the path of the encoded image: "
    ).strip().strip('"')

    try:
        degrade_image(image_path)

    except Exception as error:
        print("Error:", error)
