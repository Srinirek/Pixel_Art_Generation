import numpy as np
import pandas as pd
import sqlite3
from PIL import Image
import random
from tqdm import tqdm

row_list = []

image_index = 0



#6 given label categories are human, non-human, food, spell/weapon, side-facing, and mirrored
labels = np.load('source/sprites_labels.npy')

image_data = np.load('Image_Data.npz')

TOTAL_IMAGES = 84000

pbar = tqdm(total=TOTAL_IMAGES, desc="Saving attributes", unit="img")

while(image_index < TOTAL_IMAGES):
    image_path = f'source/images/images/image_{image_index}.JPEG'
    array_name = f'arr_{image_index}'
    
    img = Image.open(image_path)
    palette = img.getcolors(maxcolors=10000)

    if palette is None:
        palette_size = 99999      # flag as corrupted
        dominant_color = None
    else:
        palette_size = len(palette)
        dominant_color = sorted(palette, key=lambda color: color[0])[-1][1]
    
    cur_data = image_data[array_name]
    
    brightness = np.mean(cur_data)/255.0
    contrast = np.std(cur_data)
    
    rand = random.randint(1,100)
    
    split = ''
    
    if(rand <= 80):
        split = 'training'
    elif(rand <= 90):
        split = 'verification'
    else:
        split = 'testing'
        
    row_list.append({
        "array_index" : image_index*2,
        "file_name" : image_path,
        "palette_size" : palette_size,
        "dominant_color" : str(dominant_color),
        "brightness" : brightness,
        "contrast" : contrast,
        "npz_file" : "Image_Data.npz",
        "split" : split,
        "human" : int(labels[image_index][0]),
        "non_human" : int(labels[image_index][1]),
        "consumable" : int(labels[image_index][2]),
        "spell_or_weapon" : int(labels[image_index][3]),
        "side_facing" : int(labels[image_index][4]),
        "mirrored" : 0
    })
    
    row_list.append({
        "array_index" : image_index*2+1,
        "file_name" : image_path,
        "palette_size" : palette_size,
        "dominant_color" : str(dominant_color),
        "brightness" : brightness,
        "contrast" : contrast,
        "npz_file" : "Image_Data.npz",
        "split" : split,
        "human" : int(labels[image_index][0]),
        "non_human" : int(labels[image_index][1]),
        "consumable" : int(labels[image_index][2]),
        "spell_or_weapon" : int(labels[image_index][3]),
        "side_facing" : int(labels[image_index][4]),
        "mirrored" : 1
    })
    
    
    image_index += 1
    
    pbar.update(1)
    pbar.set_postfix(
        total_arrays=len(row_list),
        current=image_index
    )
attributes = pd.DataFrame(row_list)

connection = sqlite3.connect('pixel_art_attributes.db')

attributes.to_sql('Attributes', connection, if_exists="replace", index=False)


image_data.close()
pbar.close()
connection.close()