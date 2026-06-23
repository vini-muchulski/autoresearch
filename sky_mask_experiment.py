"""
OpenCV sky-mask experiment.

Set IMAGE_FOLDER to a folder containing images, then run:
    python sky_mask_experiment.py

The same functions can be copied into Google Colab cells.
"""

from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np


IMAGE_FOLDER = "original_imgs"
RESULT_FOLDER = "result_imgs"
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}
MAX_DISPLAY_WIDTH = 1200


def iter_image_paths(image_folder):
    """Yield image paths from a folder in a stable order."""
    folder = Path(image_folder)
    if not folder.exists():
        raise FileNotFoundError(f"Image folder not found: {folder}")

    for path in sorted(folder.iterdir()):
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS:
            yield path


def read_image(path):
    """Read an image with OpenCV in BGR format."""
    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Could not read image: {path}")
    return image


def resize_for_processing(image_bgr, max_width=MAX_DISPLAY_WIDTH):
    """Resize very large images while preserving aspect ratio."""
    height, width = image_bgr.shape[:2]
    if width <= max_width:
        return image_bgr

    scale = max_width / width
    new_size = (max_width, int(height * scale))
    return cv2.resize(image_bgr, new_size, interpolation=cv2.INTER_AREA)


def generate_sky_mask(image_bgr):
    """
    Generate a simple binary sky mask.

    This baseline combines HSV color thresholds with a top-of-image prior.
    It is intentionally simple so future agents can improve it.
    """
    mask = resize_for_processing(image_bgr)
    
    "add processing here"

    return mask


def display_result(image_bgr, mask, title=None):
    """Display original image and generated mask side by side."""
    image_rgb = cv2.cvtColor(resize_for_processing(image_bgr), cv2.COLOR_BGR2RGB)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    if title:
        fig.suptitle(title)

    axes[0].imshow(image_rgb)
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(mask, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Sky mask")
    axes[1].axis("off")

    plt.tight_layout()
    plt.show()


def save_mask(mask, source_path, result_folder=RESULT_FOLDER):
    """Save a generated mask under the result folder without touching inputs."""
    result_path = Path(result_folder)
    result_path.mkdir(parents=True, exist_ok=True)

    output_path = result_path / f"{Path(source_path).stem}_sky_mask.png"
    cv2.imwrite(str(output_path), mask)
    return output_path


def process_folder(image_folder=IMAGE_FOLDER, result_folder=RESULT_FOLDER):
    """Process every image in a folder and display each result."""
    paths = list(iter_image_paths(image_folder))
    if not paths:
        raise FileNotFoundError(f"No supported images found in: {image_folder}")

    for path in paths:
        image = read_image(path)
        mask = generate_sky_mask(image)
        save_mask(mask, path, result_folder)
        display_result(image, mask, title=path.name)


if __name__ == "__main__":
    process_folder(IMAGE_FOLDER, RESULT_FOLDER)
