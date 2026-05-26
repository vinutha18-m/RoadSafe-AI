import os
import random
import shutil

# Source folders
image_src = "India/test/images"
label_src = "dataset/train/labels"

# Destination folders
image_dst = "dataset/train/images"
label_dst = "dataset/train/labels"

os.makedirs(image_dst, exist_ok=True)
os.makedirs(label_dst, exist_ok=True)

# Get all images
images = [x for x in os.listdir(image_src) if x.endswith(".jpg")]

# Pick 300 random images
sample_images = random.sample(images, 300)

for img in sample_images:

    # Copy image
    shutil.copy(
        os.path.join(image_src, img),
        os.path.join(image_dst, img)
    )

    # Matching txt file
    txt = img.replace(".jpg", ".txt")

    txt_path = os.path.join(label_src, txt)

    if os.path.exists(txt_path):

        shutil.copy(
            txt_path,
            os.path.join(label_dst, txt)
        )

print("300 images copied successfully")