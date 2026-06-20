from PIL import Image
from tqdm import tqdm
import numpy as np
from pathlib import Path

image_counter = 0

image_path = f'source/images/images/image_{image_counter}.JPEG'

image_information = []

image_files = list(Path('source/images/images').glob('*.JPEG'))
total_images = len(image_files)

pbar = tqdm(total=total_images, desc="Processing images", unit="img")

while(image_counter < total_images):
    image_path = f'source/images/images/image_{image_counter}.JPEG'
    try:
        img_reg = Image.open(image_path)
        
        image_information.append(np.asarray(img_reg))
        
        img_mirrored = Image.open(image_path).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        
        image_information.append(np.asarray(img_mirrored))
        
        image_counter += 1
        
        pbar.update(1)
        pbar.set_postfix(
            total_arrays=len(image_information),
            current=image_counter
        )
        
    except FileNotFoundError:
        break
    
pbar.close()

np.savez('Image_Data',*image_information)

print(len(image_information))