# Video Edition

This project demonstrates the application of projective geometry and homography transformations to video frames using Python, NumPy and OpenCV.

The main objective is to overlay a logo onto a goal in a video, adapting its perspective to match the goal's position and orientation in each frame.



## Contents

### `main.py` – Perspective Transformation on Video

Implements a perspective transformation to project a logo onto a goal throughout a video sequence.

- **Image Loading:** Load the logo, video frames and corresponding goal corner coordinates.
- **Homography Estimation:** Compute the homography matrix using four corresponding corner points between the logo and the goal.
- **Perspective Transformation:** Apply the homography using `cv2.warpPerspective()` to align the logo with the goal's perspective.
- **Image Overlay:** Blend the transformed logo with the original video frames using `cv2.addWeighted()`.
- **Frame-by-Frame Processing:** Recalculate the homography for each frame to account for camera movement and changes in perspective.
- **Video Generation:** Combine the processed frames into an output video using OpenCV's `VideoWriter`.



## Resources

The project requires the following input files:

- `resources/u-tad-logo.jpg` – Logo to be projected onto the goal.
- `resources/frames/` – Reference video frames.
- `resources/img_001.jpg` to `resources/img_129.jpg` – Frames used to generate the output video.
- `resources/pts_porteria.txt` – Coordinates of the four goal corners for each frame.



## Requirements

- Python
- NumPy
- Matplotlib
- OpenCV

Install the required libraries:

```bash
pip install numpy matplotlib opencv-python
```

## Execution

Run the main script from the project directory:

```bash
python main.py
```

The resulting video is saved as `video.mp4` in the current working directory.