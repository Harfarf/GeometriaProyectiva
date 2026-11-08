import cv2
import matplotlib.pyplot as plt
import numpy as np



#------------------Image Data
project_folder_path = "./GeometriaProyectiva/FinalProject"
frame1 = cv2.imread(project_folder_path + "/datos/imagenes/img_001.jpg", cv2.IMREAD_COLOR)
frame_height, frame_width, _ = frame1.shape

chess_cell_size = 4
chess_dimensions = (9, 6) #is not squares is internal corners
chess_width = chess_cell_size * (chess_dimensions[0] - 1) # X axis
chess_height = chess_cell_size * (chess_dimensions[1] - 1) # Y axis

purple_color = (180, 50, 180) #bgr
orange_color = (0, 165, 255) #bgr



#------------------Helper Functions
def ApplyHomographyToPoints(points, HomographyToApply):
    transformed_points = []

    for point in points:
        x, y, w = HomographyToApply @ np.array([point[0], point[1], 1]) #convert to proyective

        new_x = int(np.round(x / w)) #round y paso a euclidean
        new_y = int(np.round(y / w))

        transformed_points.append([new_x, new_y])

    return np.array(transformed_points, dtype=np.int32)



#------------------Generate Chess Arrays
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

#------------------Generate Homography #TODO: not use findhomography??
Homography, _ = cv2.findHomography(chess_corners_image, chess_corners_real_world, cv2.RANSAC) # Image points → ChessBoard coordinates
Homography = Homography / Homography[2, 2] #divide every element by last element so that last element is '1'
Homography_inv = np.linalg.inv(Homography) # ChessBoard coordinates → Image points

#------------------Paint First Square
square_in_chessBoard = frame1.copy()
square_real_world = np.array([
    [0, 0],
    [8, 0],
    [8, 8],
    [0, 8]
])
square_in_image = ApplyHomographyToPoints(square_real_world, Homography_inv)
cv2.drawContours(
    square_in_chessBoard, [square_in_image],
    -1, orange_color, 3
)

#------------------Paint Second Square
square2_in_chessBoard = frame1.copy()
square2_real_world = np.array([
    [2, 2],
    [10, 2],
    [10, 10],
    [2, 10]
])
square2_in_image = ApplyHomographyToPoints(square2_real_world, Homography_inv)
cv2.drawContours(
    square2_in_chessBoard, [square2_in_image],
    -1, purple_color, 3
)

#------------------Visualize Result
plt.imshow(frame1)
plt.show()

#------------------Save Data
np.savetxt(project_folder_path +"/resultados/parte1_H.txt", Homography)
cv2.imwrite(project_folder_path +"/resultados/parte1_2.png", square_in_chessBoard)
cv2.imwrite(project_folder_path +"/resultados/parte1_3.png", square2_in_chessBoard)