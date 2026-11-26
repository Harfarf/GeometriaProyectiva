--------------------------------------------------
IMAGE EDITION
--------------------------------------------------

This project explores image manipulation and geometric transformations using Python, NumPy, OpenCV and Matplotlib.

It covers basic image processing operations as well as the application of projective geometry concepts to digital images.

---
---

## Contents

### `main.py` – Geometric Transformations

Demonstrates image transformations using homogeneous coordinates and transformation matrices.

- **Translation:** Apply translations using homogeneous transformation matrices.
- **Rotation:** Rotate images around their center using rotation matrices.
- **Homography:** Combine multiple transformations through matrix multiplication.
- **Forward Mapping:** Transform source pixels into their corresponding destination coordinates.
- **Backward Mapping:** Map destination pixels back to the source image.
- **OpenCV Implementation:** Apply perspective transformations using `cv2.warpPerspective()`.

The script compares the results obtained through OpenCV, forward mapping and backward mapping.


### `image_processing.py` – Image Processing Examples

Contains practical examples of basic image manipulation using OpenCV and NumPy.

- Image creation and drawing shapes
- Image visualization with OpenCV and Matplotlib
- Pixel value manipulation
- Color channel extraction and modification
- Image cropping and Region of Interest (ROI) selection
- Image resizing and flipping
- Saving modified images


### `environment_info.py` – Environment Information

Displays the installed versions of Python and the main libraries used in the project.


---
---
## Requirements

- Python
- NumPy
- Matplotlib
- OpenCV

Install the required libraries:

```bash
pip install numpy matplotlib opencv-python
```

---
---
## Execution

Run the main implementation from the project directory:

```bash
python main.py
```

Run the image processing examples:

```bash
python image_processing.py
```
