"""
WebP to JPEG converter logic.
"""

import os
from pathlib import Path
from PIL import Image


def find_webp_files(folder: str) -> list[Path]:
    """Return all .webp files in the given folder."""
    return list(Path(folder).glob("*.webp"))


def convert_image(webp_path: Path, output_folder: Path, quality: int = 90) -> Path:
    """Convert a single WebP image to JPEG and save to output folder."""
    output_folder.mkdir(parents=True, exist_ok=True)

    jpeg_path = output_folder / (webp_path.stem + ".jpg")

    with Image.open(webp_path) as img:
        rgb_img = img.convert("RGB")
        rgb_img.save(jpeg_path, "JPEG", quality=quality)

    return jpeg_path


def convert_all(input_folder: str, output_folder: str, quality: int = 90, progress_callback=None) -> dict:
    """
    Convert all WebP files in input_folder to JPEG in output_folder.

    Returns a dict with 'converted', 'failed', and 'skipped' counts.
    """
    files = find_webp_files(input_folder)
    results = {"converted": [], "failed": []}

    for index, webp_path in enumerate(files):
        try:
            jpeg_path = convert_image(webp_path, Path(output_folder), quality)
            results["converted"].append(jpeg_path)
        except Exception as e:
            results["failed"].append((webp_path, str(e)))

        if progress_callback:
            progress_callback(index + 1, len(files))

    return results
