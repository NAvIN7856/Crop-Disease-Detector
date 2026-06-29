from pathlib import Path

dataset_path = Path("../../datasets/plantvillage dataset")

total_images = 0

print("-" * 40)

for class_dir in sorted(dataset_path.iterdir()):
    if class_dir.is_dir():
        count = len(list(class_dir.glob("*")))
        total_images += count
        print(f"{class_dir.name}: {count}")

print("-" * 40)
print(f"Total Images: {total_images}")