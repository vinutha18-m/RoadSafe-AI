import os
import random
import shutil
import xml.etree.ElementTree as ET

# SOURCE PATHS
xml_folder = "India/train/annotations/xmls"
image_folder = "India/train/images"

# DESTINATION PATHS
new_image_folder = "dataset/train/images"
new_label_folder = "dataset/train/labels"

os.makedirs(new_image_folder, exist_ok=True)
os.makedirs(new_label_folder, exist_ok=True)

# Classes
classes = {
    "D00": 0,
    "D10": 1,
    "D20": 2,
    "D40": 3
}

# Get all images
all_images = [
    x for x in os.listdir(image_folder)
    if x.endswith(".jpg")
]

# RANDOMLY PICK 300
sample_images = random.sample(all_images, 300)

count = 0

for img_file in sample_images:

    # Copy image
    shutil.copy(
        os.path.join(image_folder, img_file),
        os.path.join(new_image_folder, img_file)
    )

    # Matching XML
    xml_file = img_file.replace(".jpg", ".xml")

    xml_path = os.path.join(xml_folder, xml_file)

    if not os.path.exists(xml_path):
        continue

    tree = ET.parse(xml_path)
    root = tree.getroot()

    size = root.find("size")

    w = int(size.find("width").text)
    h = int(size.find("height").text)

    yolo_lines = []

    for obj in root.findall("object"):

        cls = obj.find("name").text

        if cls not in classes:
            continue

        cls_id = classes[cls]

        xmlbox = obj.find("bndbox")

        xmin = int(xmlbox.find("xmin").text)
        xmax = int(xmlbox.find("xmax").text)

        ymin = int(xmlbox.find("ymin").text)
        ymax = int(xmlbox.find("ymax").text)

        # YOLO FORMAT
        x_center = ((xmin + xmax) / 2) / w
        y_center = ((ymin + ymax) / 2) / h

        width = (xmax - xmin) / w
        height = (ymax - ymin) / h

        line = f"{cls_id} {x_center} {y_center} {width} {height}"

        yolo_lines.append(line)

    # SAVE TXT
    txt_name = xml_file.replace(".xml", ".txt")

    with open(os.path.join(new_label_folder, txt_name), "w") as f:
        f.write("\n".join(yolo_lines))

    count += 1

print("Final dataset created:", count)