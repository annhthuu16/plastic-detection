import os

# paths
train_img_dir = "images/train"
missing_file = "missing_val_labels.txt"  # adjust if different

# read all missing images
with open(missing_file, "r") as f:
    missing_images = [line.strip() for line in f if line.strip()]

# delete them from train folder
for img in missing_images:
    filename = f"{img}.jpg"  # add extension
    path = os.path.join(train_img_dir, filename)
    
    if os.path.exists(path):
        os.remove(path)
        print(f"✅ Removed {filename} from train/")
    else:
        print(f"⚠️ Not found in train/: {filename}")
