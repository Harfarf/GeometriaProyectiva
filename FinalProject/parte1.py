import cv2
import matplotlib.pyplot as plt
import numpy as np


#------------------Logo Data
frame1 = cv2.imread("./GeometriaProyectiva/FinalProject/datos/imagenes/img_001.jpg", cv2.IMREAD_COLOR)
frame_height, frame_width, _ = frame1.shape

chess_cell_size = 4
chess_dimensions = (9, 6) #is not sqares is internal corners
chess_width = chess_cell_size * chess_dimensions[0] # X axis
chess_height = chess_cell_size * chess_dimensions[1] # Y axis

#------------------Generate Chess Arrays
chess_corners_real_world = np.array([
    [0, 0],
    [0, chess_height],
    [chess_width, chess_height],
    [chess_width, 0]
])

_, chess_corners_image = cv2.findChessboardCorners(frame1, chess_dimensions, flags=None)
chess_corners_image = np.array([
    [int(min(p[0] for p in chess_corners_image)), int(min(p[1] for p in chess_corners_image))], # smallest X, smallest Y
    [int(max(p[0] for p in chess_corners_image)), int(min(p[1] for p in chess_corners_image))], # largest X, smallest Y
    [int(max(p[0] for p in chess_corners_image)), int(max(p[1] for p in chess_corners_image))], # largest X, largest Y
    [int(min(p[0] for p in chess_corners_image)), int(max(p[1] for p in chess_corners_image))]  # smallest X, largest Y
])

#------------------Generate Homography
Homography, _ = cv2.findHomography(chess_corners_image, chess_corners_real_world, cv2.RANSAC)



#------------------Visualize Result
print("Homography",Homography)
plt.imshow(frame1)
plt.show()