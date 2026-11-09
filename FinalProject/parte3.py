import cv2
import matplotlib.pyplot as plt
import numpy as np

import HelperFunctions



#------------------Image Data
project_folder_path = "./GeometriaProyectiva/FinalProject"
frame1 = cv2.imread(project_folder_path + "/datos/imagenes/img_001.jpg", cv2.IMREAD_COLOR)
frame_height, frame_width, _ = frame1.shape

chess_cell_size = 4
chess_dimensions = (9, 6)
chess_width = chess_cell_size * (chess_dimensions[0] - 1) # X axis
chess_height = chess_cell_size * (chess_dimensions[1] - 1) # Y axis

#------------------Chess Dimensions Arrays
chess_corners_real_world = np.array([
    [0, 0],
    [0, chess_height],
    [chess_width, chess_height],
    [chess_width, 0]
])

_, chess_corners_image = cv2.findChessboardCorners(frame1, chess_dimensions)
chess_corners_image = np.array([
    chess_corners_image[45], #bottom left
    chess_corners_image[0],  #top left
    chess_corners_image[8],  #top right
    chess_corners_image[53]  #bottom right
])

#------------------Matrixes to apply
Homography = HelperFunctions.GetHomographyDLT(chess_corners_image, chess_corners_real_world)
calibration_matrix = np.loadtxt(project_folder_path+"./datos/K.txt")

#------------------Draw Axis
dist_coeffs = np.zeros((5, 1))
rotation_vector = np.array([[0.0], [0.0], [0.0]])
translation_vector = np.array([[0.0], [0.0], [0.0]])
cv2.drawFrameAxes(frame1, calibration_matrix, dist_coeffs, rotation_vector, translation_vector, length=3, thickness=2)

#------------------Visualize Result
plt.imshow(frame1)
plt.show()