import os
from glob import glob

# 👇 Change these to your dataset folders
images_dir = "images/train"   # e.g. dataset/images/train
labels_dir = "labels/train"   # e.g. dataset/labels/train

# Supported image extensions
image_exts = [".jpg", ".jpeg", ".png"]

def check_annotations(images_dir, labels_dir):
    images = []
    for ext in image_exts:
        images.extend(glob(os.path.join(images_dir, f"*{ext}")))

    print(f"Found {len(images)} images.")
    
    missing_labels = []
    empty_labels = []

    for img_path in images:
        base_name = os.path.splitext(os.path.basename(img_path))[0]
        label_path = os.path.join(labels_dir, base_name + ".txt")

        if not os.path.exists(label_path):
            missing_labels.append(img_path)
        else:
            with open(label_path, "r") as f:
                lines = [line.strip() for line in f.readlines() if line.strip()]
                if len(lines) == 0:
                    empty_labels.append(img_path)

    print("\nImages with MISSING label files:", len(missing_labels))
    for m in missing_labels:
        print("  -", m)

    print("\nImages with EMPTY label files:", len(empty_labels))
    for e in empty_labels:
        print("  -", e)


# Run check
check_annotations(images_dir, labels_dir)
