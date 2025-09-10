
import os, uuid
import numpy as np
import png  # pip install pypng

def safe_path(path: str) -> str:
    """Return safe path for Windows long path support."""
    if os.name == "nt":
        return r"\\?\{}".format(os.path.abspath(path))
    return path

def process_file_to_row(file_path, target_length):
    """
    Read hex file, pad/truncate to target_length,
    and return a flattened RGB row (list of ints).
    """
    with open(file_path, "rb") as f:
        data = f.read()

    # Pad or truncate
    if len(data) < target_length:
        data += b"\x00" * (target_length - len(data))
    else:
        data = data[:target_length]

    # Convert to RGB pixels
    pixels = np.frombuffer(data, dtype=np.uint8)
    width = (target_length + 2) // 3  # number of RGB pixels per row

    # Ensure multiple of 3
    if len(pixels) < width * 3:
        pixels = np.pad(pixels, (0, width * 3 - len(pixels)), constant_values=0)

    row_pixels = pixels.reshape((width, 3))
    return row_pixels.flatten().tolist()  # flattened row

def build_image_for_folder(folder, hex_files, target_length, target_file_count, output_dir, root_folder):
    """Build one PNG image for a single subfolder, streaming rows directly to disk."""
    file_list = [safe_path(os.path.join(folder, f)) for f in hex_files]
    total_files = len(file_list)

    # Step 1: Add dummy rows if needed
    missing = target_file_count - total_files
    total_files += missing

    if total_files == 0:
        print(f"⚠️ No files in {folder}, skipping.")
        return

    # Step 2: Prepare PNG writer
    width = (target_length + 2) // 3
    height = total_files

    # Create unique relative folder name for PNG
    rel_path = os.path.relpath(folder, root_folder)
    safe_name = rel_path.replace("\\", "_").replace("/", "_")
    output_path = os.path.join(output_dir, f"{safe_name}.png")

    print(f"➡️ Processing {folder}")
    print(f"   Found {len(hex_files)} .hex files, Target rows = {target_file_count}")
    print(f"   Output image size = {width}x{height}")

    writer = png.Writer(width=width, height=height, bitdepth=8, greyscale=False)

    # Step 3: Row generator
    def row_generator():
        for file_path in file_list:
            yield process_file_to_row(file_path, target_length)
        if missing > 0:
            dummy_row = [0] * (width * 3)
            for _ in range(missing):
                yield dummy_row

    # Step 4: Write PNG directly to disk
    with open(output_path, "wb") as f:
        writer.write(f, row_generator())

    print(f"   ✅ Saved PNG: {output_path}")

def normalize_and_build_images(root_folder, target_length, target_file_count, output_dir="hex_pngs"):
    """Walk through subfolders, build one PNG per subfolder."""
    os.makedirs(output_dir, exist_ok=True)

    for folder, _, files in os.walk(root_folder):
        # Skip root folder
        if folder == root_folder:
            continue

        hex_files = [f for f in files if f.lower().endswith(".hex")]
        if hex_files or target_file_count > 0:
            build_image_for_folder(folder, hex_files, target_length, target_file_count, output_dir, root_folder)

    print("\n--- Completed ---\nAll subfolders processed, PNG images stored in:", output_dir)


# ------------------ CONFIG ------------------
root_folder = r"/Users/91.prince/Prince's folders/Model/Hexcode"
target_length = 1291482   # fixed length for each file (bytes)
target_file_count = 7407   # number of rows (files) per folder
output_dir = "hex_pngs"
# --------------------------------------------

normalize_and_build_images(root_folder, target_length, target_file_count, output_dir=output_dir)