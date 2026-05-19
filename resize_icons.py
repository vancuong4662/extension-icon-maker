"""
resize_icons.py — Chrome Extension Icon Generator
Reads icon.png from the project root and resizes it into standard
Chrome extension icon sizes, saving them to the icons/ folder.
"""

import sys
from pathlib import Path
from PIL import Image

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
ICON_SIZES = [16, 32, 48, 64, 128]
SOURCE_FILE = Path(__file__).parent / "icon.png"
OUTPUT_DIR = Path(__file__).parent / "icons"


def get_existing_icons() -> list[Path]:
    """Return a list of icon*.png files already present in OUTPUT_DIR."""
    if not OUTPUT_DIR.exists():
        return []
    return sorted(OUTPUT_DIR.glob("icon*.png"))


def confirm_overwrite(existing: list[Path]) -> bool:
    """Warn the user about existing files and ask for confirmation."""
    print("\n[WARNING] The following files already exist in the 'icons/' folder:")
    for f in existing:
        print(f"  - {f.name}")
    print()

    while True:
        answer = input("Overwrite existing files? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("  Please enter 'y' or 'n'.")


def resize_icons(source: Path, output_dir: Path, sizes: list[int]) -> list[Path]:
    """Open source image, resize to each size using BICUBIC, and save."""
    img = Image.open(source).convert("RGBA")
    created = []

    for size in sizes:
        resized = img.resize((size, size), Image.Resampling.BICUBIC)
        out_path = output_dir / f"icon{size}.png"
        resized.save(out_path)
        created.append(out_path)
        print(f"  Created: {out_path.relative_to(Path.cwd())}")

    return created


def main() -> None:
    # 1. Validate source file
    if not SOURCE_FILE.exists():
        print(f"[ERROR] Source file not found: {SOURCE_FILE}")
        print("  Place an 'icon.png' file in the same directory as this script and try again.")
        sys.exit(1)

    # 2. Check for existing icons and ask for confirmation if needed
    existing = get_existing_icons()
    if existing:
        if not confirm_overwrite(existing):
            print("\nOperation cancelled. No files were changed.")
            sys.exit(0)

    # 3. Create output directory if it doesn't exist
    OUTPUT_DIR.mkdir(exist_ok=True)

    # 4. Resize and save
    print(f"\nProcessing '{SOURCE_FILE.name}' → icons/ ...")
    print()
    created = resize_icons(SOURCE_FILE, OUTPUT_DIR, ICON_SIZES)

    # 5. Summary
    print()
    print(f"Done! {len(created)} icon(s) saved to '{OUTPUT_DIR.relative_to(Path.cwd())}'.")


if __name__ == "__main__":
    main()
