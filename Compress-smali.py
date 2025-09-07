import os
import re

def normalize_smali_file(file_path: str):
    """Normalize the .smali file contents and overwrite it."""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return

    cleaned_lines = []
    seen = set()

    for line in lines:
        # Remove comments (anything after # or //)
        line = re.sub(r"#.*", "", line)
        line = re.sub(r"//.*", "", line)

        # Remove curly brackets
        line = line.replace("{", "").replace("}", "")

        # Remove registers (v0, v1, p0, p1, etc.)
        line = re.sub(r"\b[vp]\d+\b", "", line)

        # Remove single-length characters (isolated letters/numbers)
        line = re.sub(r"\b\w\b", "", line)

        # Remove unnecessary words (example: 'prologue', 'line', etc. – you can add more)
        line = re.sub(r"\b(prologue|line|end|restart|source)\b", "", line, flags=re.IGNORECASE)

        # Remove hyphen-connected words (e.g., abc-def → abcdef)
        line = re.sub(r"(\w)-(\w)", r"\1\2", line)

        # Remove special characters except dot and underscore
        line = re.sub(r"[^a-zA-Z0-9._\s]", " ", line)

        # Normalize spaces
        line = re.sub(r"\s+", " ", line).strip()

        # Skip empty lines
        if not line:
            continue

        # Remove duplicates
        if line not in seen:
            seen.add(line)
            cleaned_lines.append(line)

    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("\n".join(cleaned_lines))
        print(f"Normalized: {file_path}")
    except Exception as e:
        print(f"Error writing {file_path}: {e}")


def normalize_all_smali(root_folder: str):
    """Walk through all subfolders and normalize .smali files."""
    for subdir, _, files in os.walk(root_folder):
        for filename in files:
            if filename.endswith(".smali"):
                file_path = os.path.join(subdir, filename)
                normalize_smali_file(file_path)


if __name__ == "__main__":
    main_folder = "/Users/91.prince/Prince's folders/Model/_smali_files"  # 🔹 Change this path
    normalize_all_smali(main_folder)