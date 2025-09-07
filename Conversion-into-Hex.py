import os

def convert_to_hex(input_path, output_path):
    """Read a file, convert content to hex, and save it."""
    with open(input_path, "rb") as f:  # read in binary mode
        content = f.read()
        hex_content = content.hex()

    # ensure output folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # save as .hex file
    with open(output_path, "w") as f:
        f.write(hex_content)


def process_main_folder(main_folder, output_folder):
    """Traverse folders, convert .smali files to hex, and save in output_folder."""
    for root, _, files in os.walk(main_folder):
        for file in files:
            if file.endswith(".smali"):
                input_path = os.path.join(root, file)
                
                # create parallel output path (replace main_folder with output_folder)
                relative_path = os.path.relpath(root, main_folder)
                output_dir = os.path.join(output_folder, relative_path)
                output_file = os.path.join(output_dir, file.replace(".smali", ".hex"))

                convert_to_hex(input_path, output_file)
                print(f"Converted: {input_path} -> {output_file}")


if __name__ == "__main__": 
    main_folder ="/Users/91.prince/Prince's folders/Model/_smali_files"   # <- change this
    output_folder = "/Users/91.prince/Prince's folders/Model/Hexcode"       # <- will be created

    process_main_folder(main_folder, output_folder)