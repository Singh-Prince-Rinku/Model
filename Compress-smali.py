import os
import re

def normalize_smali_file(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    cleaned_lines = []
    seen = set()

    for line in lines:
        # 1. Remove comments
        line = re.sub(r"#.*", "", line)

        # 2. Remove registers (v0, v1, p0, etc.) and curly brackets
        line = re.sub(r"\bv\d+\b", "", line)
        line = re.sub(r"\bp\d+\b", "", line)
        line = line.replace("{", "").replace("}", "")

        # 3. Remove unnecessary words (customize list)
        unnecessary_words = ["const", "goto", "return", "line", "param"]
        for word in unnecessary_words:
            line = re.sub(rf"\b{word}\b", "", line)

        # 4. Remove special characters except alphanumeric and underscore
        line = re.sub(r"[^a-zA-Z0-9_\s]", " ", line)

        # 5. Remove single-length characters
        line = re.sub(r"\b[a-zA-Z0-9]\b", "", line)

        # 6. Remove hyphen-connected words (e.g. "abc-def" → "abcdef")
        line = line.replace("-", "")

        # 7. Remove unnecessary spaces
        line = re.sub(r"\s+", " ", line).strip()

        # 8. Skip duplicate lines
        if line and line not in seen:
            seen.add(line)
            cleaned_lines.append(line)

    # 9. Final pass - remove any remaining special characters
    final_text = "\n".join(cleaned_lines)
    final_text = re.sub(r"[^a-zA-Z0-9_\s]", " ", final_text)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(final_text)


def normalize_all_smali(root_folder):
    for subdir, _, files in os.walk(root_folder):
        for file in files:
            if file.endswith(".smali"):
                file_path = os.path.join(subdir, file)
                print(f"Normalizing: {file_path}")
                normalize_smali_file(file_path)


if __name__ == "__main__":
    root_folder = r"/Users/91.prince/Prince's folders/Model/smali_part1"
    normalize_all_smali(root_folder)
    print("✅ Normalization complete!")