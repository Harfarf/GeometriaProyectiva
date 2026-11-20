import cv2
import numpy as np

import ChessData
import parte4


#------------------Video Data
codec = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter(
    ChessData.project_folder_path + "/resultados/parte5.mp4",
    codec,
    30,
    (ChessData.frame_width, ChessData.frame_height)
)


#------------------Paint Squares in Video
for i in range(1,360):
    frame_name = ChessData.project_folder_path + f"/datos/imagenes/img_{i:03d}.jpg"
    current_frame = cv2.imread(frame_name)

    #------Get chess board corners per frame
    corners_found, chess_corners_image = cv2.findChessboardCorners(current_frame, ChessData.chess_dimensions)

    if not corners_found:
        video.write(current_frame)
        continue

    #------Get & Apply projection matrix per frame
    Rotation_Matrix, Translation_Vector = parte4.GetProjectionMatrix(ChessData.chess_corners_real_world, chess_corners_image)


    #------Add frame to video
    video.write(current_frame)


#------------------Save Data
video.release()
print("-----------video 5 generated!")