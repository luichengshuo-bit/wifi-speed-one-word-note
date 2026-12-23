"""Generates the winning make.fun one-word Wi-Fi speed entry."""

import os

ENTRY_TEXT = "Dial-up — fax machine dying in the router."

def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "entry.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {file_path}")
    except OSError:
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Fallback: successfully wrote entry to {fallback_path}")

if __name__ == "__main__":
    main()
