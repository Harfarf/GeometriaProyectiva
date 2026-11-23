import cv2
import numpy as np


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
#cv2.drawChessboardCorners(frame1, chess_dimensions, chess_corners_image, _)
chess_corners_image = np.array([
    chess_corners_image[45], #bottom left
    chess_corners_image[0],  #top left
    chess_corners_image[8],  #top right
    chess_corners_image[53]  #bottom right
])


#------------------Calibration matrix: camera's intrinsic parameters. Constant as long as its configuration doesn't change.
K_calibration_matrix = np.loadtxt(project_folder_path + "./datos/K.txt")

#------------------Colors in bgr
purple_color = (180, 50, 180)
orange_color = (0, 165, 255)
green_color = (100, 220, 0)
cyan_color = (255, 220, 0)
yellow_color = (0, 240, 255)
pink_color = (150, 100, 230)