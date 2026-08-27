import base64
import os
from pathlib import Path


SUPPORTED_FORMATS = [".png", ".jpg", ".jpeg"]
MAX_IMAGES = 5


def load_images(image_paths: list[str]) -> list[dict]:
    """
    Takes a list of image file paths, validates them,
    and returns a list of dicts ready for the Claude API.
    """
    if len(image_paths) == 0:
        raise ValueError("No images provided. Please upload at least 1 screenshot.")

    if len(image_paths) > MAX_IMAGES:
        raise ValueError(f"Too many images. Maximum allowed is {MAX_IMAGES}, you provided {len(image_paths)}.")

    images = []

    for path_str in image_paths:
        path = Path(path_str)

        # Check file exists
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path_str}")

        # Check file format
        if path.suffix.lower() not in SUPPORTED_FORMATS:
            raise ValueError(f"Unsupported file type: {path.suffix}. Use PNG or JPG.")

        # Read and encode to base64
        with open(path, "rb") as f:
            image_data = base64.standard_b64encode(f.read()).decode("utf-8")

        # Detect media type
        media_type = "image/jpeg" if path.suffix.lower() in [".jpg", ".jpeg"] else "image/png"

        images.append({
            "file_name": path.name,
            "media_type": media_type,
            "data": image_data
        })

    return images


def get_images_from_folder(folder_path: str) -> list[dict]:
    """
    Convenience function: loads all supported images from a folder.
    """
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    image_paths = [
        str(folder / f)
        for f in os.listdir(folder)
        if Path(f).suffix.lower() in SUPPORTED_FORMATS
    ]

    if len(image_paths) == 0:
        raise ValueError(f"No supported images found in {folder_path}")

    return load_images(image_paths)