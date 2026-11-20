import cv2
import numpy as np

import ChessData
import HelperFunctions
import datos.camera_calibration_show_extrinsics as CameraCalibration



camera_poses = []






CameraCalibration[ChessData.K_calibration_matrix] [0.064/2] [0.048/2] [40] [True]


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

    #------Get & Save projection matrix per frame
    Rotation_Matrix, Translation_Vector = HelperFunctions.GetProjectionMatrix(ChessData.chess_corners_real_world, chess_corners_image)
    camera_poses.append({
        "frame": i,
        "rotationMatrix": Rotation_Matrix.copy(),
        "translationVector": Translation_Vector.copy()
    })


    #------Add frame to video
    video.write(current_frame)


#------------------Save Data
video.release()
print("-----------video 5 generated!")