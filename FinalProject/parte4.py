import cv2
import numpy as np

import HelperFunctions
import ChessData


cube_size = ChessData.chess_cell_size * 2
cube_points_real_world = np.array([
    [0, 0, 0],
    [0, cube_size, 0],
    [cube_size, cube_size, 0],
    [cube_size, 0, 0],
    [0, 0, cube_size],
    [0, cube_size, cube_size],
    [cube_size, cube_size, cube_size],
    [cube_size, 0, cube_size],
])


dist_coeffs = np.zeros((5, 1))



#------------------Video Data
codec = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter(
    ChessData.project_folder_path + "/resultados/parte4.mp4",
    codec,
    30,
    (ChessData.frame_width, ChessData.frame_height)
)


#------------------Paint Squares in Video
for i in range(1,735):
    frame_name = ChessData.project_folder_path + f"/datos/imagenes/img_{i:03d}.jpg"
    current_frame = cv2.imread(frame_name)

    #------Get chess board corners per frame
    corners_found, chess_corners_image = cv2.findChessboardCorners(current_frame, ChessData.chess_dimensions)

    if not corners_found:
        video.write(current_frame)
        continue

    #------Get & Apply projection matrix per frame
    Rotation_Matrix, Translation_Vector = HelperFunctions.GetExtrinsicParameters(ChessData.chess_corners_real_world, chess_corners_image) #ChessBoard coordinates → Camera coordinates (Tcw)
    cube_points_in_image = HelperFunctions.ApplyProjectionToPoints(cube_points_real_world, Rotation_Matrix, Translation_Vector)

    #------------------Draw Cube
    contours_face_bottom = cube_points_in_image[:4]
    contours_face_top = cube_points_in_image[4:]
    contours_face_2 = np.array([cube_points_in_image[1],cube_points_in_image[5],cube_points_in_image[4],cube_points_in_image[0]])
    contours_face_3 = np.array([cube_points_in_image[0],cube_points_in_image[4],cube_points_in_image[7],cube_points_in_image[3]])
    contours_face_4 = np.array([cube_points_in_image[3],cube_points_in_image[7],cube_points_in_image[6],cube_points_in_image[2]])
    contours_face_5 = np.array([cube_points_in_image[2],cube_points_in_image[6],cube_points_in_image[5],cube_points_in_image[1]])

    cv2.drawContours(current_frame, [contours_face_bottom], -1, ChessData.orange_color, thickness=cv2.FILLED)
    cv2.drawContours(current_frame, [contours_face_2], -1, ChessData.purple_color, thickness=cv2.FILLED)
    cv2.drawContours(current_frame, [contours_face_3], -1, ChessData.cyan_color, thickness=cv2.FILLED)
    cv2.drawContours(current_frame, [contours_face_5], -1, ChessData.green_color, thickness=cv2.FILLED)
    cv2.drawContours(current_frame, [contours_face_4], -1, ChessData.yellow_color, thickness=cv2.FILLED)
    cv2.drawContours(current_frame, [contours_face_top], -1, ChessData.pink_color, thickness=cv2.FILLED)

    #------Add frame to video
    video.write(current_frame)


#------------------Save Data
video.release()
print("-----------video 4 generated!")