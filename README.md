# autoresearch

Local bench for autonomous computer-vision experiments with OpenCV.

This repository is intentionally small. Its purpose is to give another coding
agent a clear place to iterate on image-processing ideas without GPU,
PyTorch, model training, or heavyweight ML infrastructure.

## Current experiment

Generate a Python script using OpenCV that processes every image inside the
folder specified by `IMAGE_FOLDER` and creates a binary sky mask for each
image.

Input images live in:

```text
original_imgs/
```

Files in `original_imgs/` are read-only experiment inputs. Do not modify,
overwrite, rename, resize, or delete images in that folder. Any generated
image, mask, visualization, or intermediate processing artifact must be written
under:

```text
result_imgs/
```

For each image:

- load it with OpenCV;
- generate a binary mask where sky is white and non-sky is black;
- display the original image and mask side by side with Matplotlib;
- keep the code notebook-friendly for Google Colab.

The editable experiment file is:

```text
sky_mask_experiment.py
```

## Project structure

```text
sky_mask_experiment.py  baseline script for the sky-mask experiment
program.md              instructions for the future autonomous agent
pyproject.toml          lightweight OpenCV/NumPy/Matplotlib environment
original_imgs/          read-only source images for experiments
result_imgs/            generated masks, previews, and processed outputs
```

## Setup

```bash
uv sync
```

Run the baseline locally with:

```bash
uv run sky_mask_experiment.py
```

In Google Colab, copy or upload `sky_mask_experiment.py`, set
`IMAGE_FOLDER` to the folder containing the original images, keep
`RESULT_FOLDER` pointed at an output folder, and run the file or its cells.

## Dependencies

This bench deliberately avoids:

- PyTorch;
- CUDA/GPU-only packages;
- tokenizer/data-shard tooling;
- training loops.

The intended dependency surface is only:

- `opencv-python-headless`;
- `numpy`;
- `matplotlib`.

## Experiment workflow

The future agent should modify `sky_mask_experiment.py`, run it against a
folder of images, inspect visual output, and keep changes that produce better
sky masks while keeping the implementation simple and Colab-compatible.
