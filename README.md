## Model: Smali → Hex → PNG Processing Toolkit

This repository contains a small toolkit to preprocess Android `.smali` files, convert them to `.hex`, and optionally normalize and visualize them as PNG images. It also includes utilities to analyze sizes and remove outliers.

### Repository structure
- `_smali_files/`: Source input directory containing `.smali` files (very large – ignored by Git by default).
- `Hexcode/`: Output directory containing generated `.hex` files (large – ignored by Git by default).
- `After-Padding-Image-Generations.py`: Builds one PNG per subfolder from `.hex` files after padding/truncation to a fixed byte length and row count.
- `Checking-Higest-Hexcode.py`: Scans all `.hex` files to find the maximum size and the maximum files per folder; suggests a rounded target length.
- `Compress-smali.py`: Normalizes/cleans `.smali` files in-place (removes comments, registers, isolated tokens, etc.).
- `Conversion-into-Hex.py`: Converts `.smali` files to `.hex` files into a parallel directory tree (`Hexcode/`).
- `Hex-labeling.py`: Detects and removes outlier `.hex` files by size using robust statistics (median/MAD).

### Environment
Python 3.9+ recommended. Install dependencies:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -U pip
pip install numpy pypng
```

### Typical workflow
1) Normalize smali files (optional, destructive):
```bash
python Compress-smali.py
```

2) Convert smali → hex:
```bash
python Conversion-into-Hex.py
```

3) Analyze hex corpus to choose padding length and rows:
```bash
python Checking-Higest-Hexcode.py
```
Use the printed maximums to set `target_length` and `target_file_count` in `After-Padding-Image-Generations.py`.

4) Remove outlier hex files (optional):
```bash
python Hex-labeling.py
```

5) Generate PNGs from hex (one PNG per subfolder):
```bash
python After-Padding-Image-Generations.py
```

### Configuration
Several scripts contain absolute paths pointing to this workspace, for example:
- `main_folder = "/Users/91.prince/Prince's folders/Model/_smali_files"`
- `output_folder = "/Users/91.prince/Prince's folders/Model/Hexcode"`
- `root_folder = "/Users/91.prince/Prince's folders/Model/Hexcode"`

Before running on another machine or directory, update the path variables at the bottom of each script. Prefer using environment variables or CLI args in your local forks if you need flexibility.

### Notes and cautions
- Some scripts modify files in-place (e.g., `Compress-smali.py`). Back up your data before running.
- Generated artifacts (`Hexcode/`, PNGs under `hex_pngs/`) can be very large and are ignored by Git.
- Long path handling for Windows is included via the `\\?\` prefix in several helpers.

### License
No license specified. Add one if you plan to distribute.


