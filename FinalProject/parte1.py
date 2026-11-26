import cv2
import matplotlib.pyplot as plt
import numpy as np

import HelperFunctions
import ChessData


#------------------Generate Homography
Homography = HelperFunctions.GetHomographyDLT(ChessData.chess_corners_image, ChessData.chess_corners_real_world) # Image points → ChessBoard coordinates
Homography_inv = np.linalg.inv(Homography) # ChessBoard coordinates → Image points

#------------------Paint First Square
square_in_chessBoard = ChessData.frame1.copy()
square_real_world = np.array([
    [0, 0],
    [8, 0],
    [8, 8],
    [0, 8]
])
square_in_image = HelperFunctions.ApplyHomographyToPoints(square_real_world, Homography_inv)
cv2.drawContours(
    square_in_chessBoard, [square_in_image],
    -1, ChessData.orange_color, 3
)

#------------------Paint Second Square
square2_in_chessBoard = ChessData.frame1.copy()
square2_real_world = np.array([
    [2, 2],
    [10, 2],
    [10, 10],
    [2, 10]
])
square2_in_image = HelperFunctions.ApplyHomographyToPoints(square2_real_world, Homography_inv)
cv2.drawContours(
    square2_in_chessBoard, [square2_in_image],
    -1, ChessData.purple_color, 3
)

#------------------Visualize Result
plt.subplot(1, 2, 1)
plt.imshow(square_in_chessBoard)
plt.title("Square 1")

plt.subplot(1, 2, 2)
plt.imshow(square2_in_chessBoard)
plt.title("Square 2")

plt.show()

#------------------Save Data
np.savetxt(ChessData.project_folder_path +"/resultados/parte1_H.txt", Homography_inv)
cv2.imwrite(ChessData.project_folder_path +"/resultados/parte1_2.png", square_in_chessBoard)
cv2.imwrite(ChessData.project_folder_path +"/resultados/parte1_3.png", square2_in_chessBoard)