# autoresearch

This repository is a lightweight OpenCV research bench for image-processing
experiments. The current task is sky segmentation from ordinary RGB images.

## Goal

Improve `sky_mask_experiment.py` so it processes all images in `IMAGE_FOLDER`
and displays a binary sky mask for each image. The sky must be white and
non-sky regions must be black.

The script must be compatible with Google Colab and with normal Python
execution.

## Data folders

- `original_imgs/` contains the original source images.
- Treat every file in `original_imgs/` as read-only.
- Never modify, overwrite, rename, resize in place, delete, or move files from
  `original_imgs/`.
- `result_imgs/` is the only place where generated masks, visualizations,
  resized copies, debug images, intermediate images, or other outputs should be
  written.
- If an experiment needs derived image files, create them under `result_imgs/`
  while preserving the original files unchanged.

## In-scope files

- `README.md` - repository overview.
- `pyproject.toml` - lightweight dependencies.
- `sky_mask_experiment.py` - the experiment file to modify.

## Constraints

- Do not add PyTorch, CUDA, GPU-only dependencies, or deep-learning model
  dependencies.
- Do not require a trained model.
- Do not require internet access at runtime.
- Keep the script usable in a notebook environment.
- Prefer OpenCV, NumPy, and Matplotlib.
- Keep the code organized into clear functions.

## Required behavior

The script should:

1. Use a top-level `IMAGE_FOLDER` variable.
2. Use a top-level `RESULT_FOLDER` variable for generated outputs.
3. Read common image formats from `IMAGE_FOLDER`.
4. Load images with OpenCV without modifying the source files.
5. Generate a binary sky mask with sky as white and non-sky as black.
6. Optionally resize large images for processing, but only in memory or as
   output files under `result_imgs/`.
7. Optionally use thresholding and morphology to clean the mask.
8. Display original image and mask side by side with Matplotlib.

Suggested function boundaries:

- `iter_image_paths(image_folder)`
- `read_image(path)`
- `generate_sky_mask(image_bgr)`
- `display_result(image_bgr, mask, title=None)`
- `save_mask(mask, source_path, result_folder)`
- `process_folder(image_folder)`

## Experiment loop

1. Inspect the current script and sample images.
2. Make one focused change to `sky_mask_experiment.py`.
3. Run the script locally.
4. Visually inspect the masks.
5. Keep simple improvements.
6. Revert or discard changes that make masks worse or add unnecessary
   complexity.
7. Confirm that `original_imgs/` remains unchanged and generated files go under
   `result_imgs/`.

## Evaluation notes

There is no fixed numerical metric yet. Judge quality visually:

- sky should be mostly white;
- buildings, trees, ground, and other foreground objects should be mostly
  black;
- masks should not depend on one image only;
- the method should be understandable and easy to adjust.
