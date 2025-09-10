import os
from PIL import Image

def check_image_dimensions(folder_path):
    dimensions = {}
    all_equal = True
    reference_size = None

    # Loop through all files in folder
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        # Skip non-image files
        if not os.path.isfile(file_path):
            continue

        try:
            with Image.open(file_path) as img:
                size = img.size  # (width, height)
                dimensions[file_name] = size
                print(f"{file_name}: {size}")

                # Check equality with the first image
                if reference_size is None:
                    reference_size = size
                elif size != reference_size:
                    all_equal = False

        except Exception as e:
            print(f"Skipping {file_name}: {e}")

    print("\n--- Summary ---")
    if all_equal:
        print("✅ All images have the same dimensions:", reference_size)
    else:
        print("❌ Images have different dimensions")
        for name, size in dimensions.items():
            print(f"{name}: {size}")


# 🔹 Example usage
folder = "/Users/91.prince/Prince's folders/Model/hex_pngs2"
check_image_dimensions(folder)