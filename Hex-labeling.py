import os
import numpy as np

def safe_path(path: str) -> str:
    """Return safe path for Windows long path support."""
    if os.name == "nt":
        return r"\\?\{}".format(os.path.abspath(path))
    return path

def find_and_remove_outliers(root_folder, threshold=5):
    """
    Find .hex files whose sizes are outliers compared to the cluster of other files.
    Deletes the outlier files.
    """
    file_sizes = []
    file_paths = []

    # Step 1: Collect all .hex files and their sizes
    for folder, _, files in os.walk(root_folder):
        for f in files:
            if f.lower().endswith(".hex"):
                file_path = safe_path(os.path.join(folder, f))
                try:
                    size = os.path.getsize(file_path)
                    file_sizes.append(size)
                    file_paths.append(file_path)
                except Exception as e:
                    print(f"⚠️ Skipping {file_path}: {e}")

    if not file_sizes:
        print("No .hex files found.")
        return

    sizes = np.array(file_sizes)

    # Step 2: Compute median & MAD for robust outlier detection
    median = np.median(sizes)
    mad = np.median(np.abs(sizes - median))

    if mad == 0:
        print("⚠️ All files are nearly the same size, no outliers found.")
        return

    modified_z_scores = 0.6745 * (sizes - median) / mad

    # Step 3: Delete files that are too far (outliers)
    removed_files = []
    for path, score, size in zip(file_paths, modified_z_scores, sizes):
        if abs(score) > threshold:  # threshold ~3–5
            try:
                os.remove(path)
                removed_files.append((path, size))
            except Exception as e:
                print(f"❌ Failed to delete {path}: {e}")

    # Step 4: Report
    print("\n--- Summary ---")
    print(f"Total .hex files checked: {len(file_paths)}")
    print(f"Outliers removed: {len(removed_files)}")
    for path, size in removed_files:
        print(f"   Deleted {path} (size={size})")


# ------------------ CONFIG ------------------
if __name__ == "__main__":
    root_folder = r"/Users/91.prince/Prince's folders/Model/Hexcode"
    find_and_remove_outliers(root_folder, threshold=5)