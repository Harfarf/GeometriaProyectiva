import cv2
import numpy as np

import HelperFunctions
import ChessData



squares_real_world = [
    (np.array([ #Square 1
        [0, 0],
        [8, 0],
        [8, 8],
        [0, 8]
    ]), ChessData.green_color),

    (np.array([ #Square 2
        [2, 2],
        [10, 2],
        [10, 10],
        [2, 10]
    ]), ChessData.purple_color),

    (np.array([ #Star
        [26, 19],
        [27, 16],
        [30, 16],
        [27.5, 14],
        [28.5, 11],
        [26, 13],
        [23.5, 11],
        [24.5, 14],
        [22, 16],
        [25, 16]
    ]), ChessData.orange_color),

    (np.array([ #G
        [17, 2], [14, 2], [13, 1], [13, -2],
        [14, -3], [16, -3], [16, 0], [14.5, 0],
        [16, 0], [16, -3], [14, -3], [13, -2],
        [13, 1], [14, 2], [17, 2]
    ]), ChessData.cyan_color),

    (np.array([ #E
        [18, -3], [18, 2], [21, 2],
        [18, 2], [18, -0.5], [20.5, -0.5],
        [18, -0.5], [18, -3], [21, -3]
    ]), ChessData.cyan_color),

    (np.array([ #P
        [23, -3], [23, 2], [25.5, 2],
        [26.5, 1], [26.5, 0],
        [25.5, -0.5], [23, -0.5]
    ]), ChessData.cyan_color),

    (np.array([ #R
        [28.5, -3], [28.5, 2], [32, 2],
        [32, 0], [28.5, 0],
        [32, -3], [28.5, 0], [28.5, -3]
    ]), ChessData.cyan_color)
]



#------------------Video Data
codec = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter(
    ChessData.project_folder_path + "/resultados/parte2.mp4",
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
    #cv2.drawChessboardCorners(current_frame, chess_dimensions, chess_corners_image, corners_found)

    if not corners_found:
        video.write(current_frame)
        continue

    chess_corners_image = np.array([
        chess_corners_image[45], #bottom left
        chess_corners_image[0],  #top left
        chess_corners_image[8],  #top right
        chess_corners_image[53]  #bottom right
    ])

    #------Generate Homography per frame
    Homography = HelperFunctions.GetHomographyDLT(ChessData.chess_corners_real_world, chess_corners_image)

    #------Generate Squares per frame
    for square, color in squares_real_world:
        square_in_image = HelperFunctions.ApplyHomographyToPoints(square, Homography)
        cv2.drawContours(current_frame, [square_in_image], -1, color, 3)

    #------Add frame to video
    video.write(current_frame)

#------------------Save Data
video.release()
print("-----------video 2 generated!")