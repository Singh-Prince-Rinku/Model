import os
from concurrent.futures import ThreadPoolExecutor, as_completed


def safe_path(path: str) -> str:
    """Return a safe Windows path with \\?\ prefix if needed."""
    if os.name == "nt":
        return r"\\?\{}".format(os.path.abspath(path))
    return path


def get_file_size(file_path: str):
    """Safely get file size for a given path."""
    try:
        return file_path, os.path.getsize(file_path)
    except Exception as e:
        print(f"Skipping {file_path}: {e}")
        return file_path, None


def analyze_hex_folders(root_folder, workers: int = 8):
    max_file = None
    max_length = 0
    folder_file_counts = {}

    hex_file_paths = []

    # Step 1: Collect all .hex file paths
    for folder, _, files in os.walk(root_folder):
        hex_files = [f for f in files if f.lower().endswith(".hex")]
        if not hex_files:
            continue

        folder_file_counts[folder] = len(hex_files)

        for filename in hex_files:
            file_path = safe_path(os.path.join(folder, filename))
            hex_file_paths.append((folder, filename, file_path))

    if not hex_file_paths:
        print(f"No .hex files found inside {root_folder}")
        return

    # Step 2: Get sizes in parallel
    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_to_file = {executor.submit(get_file_size, f[2]): f for f in hex_file_paths}

        for future in as_completed(future_to_file):
            (folder, filename, _) = future_to_file[future]
            _, size = future.result()
            if size is None:
                continue

            if size > max_length:
                max_length = size
                max_file = (folder, filename)

    # Step 3: Round to nearest multiple of 6
    remainder = max_length % 6
    rounded_length = max_length if remainder == 0 else max_length + (6 - remainder)

    # Step 4: Max number of files in any folder
    max_files_in_folder = max(folder_file_counts.values())

    # Output results
    print(f"\nReference file with max hex characters: {max_file[1]} in {max_file[0]}")
    print(f"Maximum hex characters found = {max_length}")
    print(f"Target length (rounded to multiple of 6) = {rounded_length}")
    print(f"Maximum number of .hex files in a folder = {max_files_in_folder}")


# Example usage
if __name__ == "__main__":
    root_folder = r"/Users/91.prince/Prince's folders/Model/Hexcode"
    analyze_hex_folders(root_folder, workers=16)  # increase workers for faster scanning