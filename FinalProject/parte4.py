import cv2
import numpy as np

import HelperFunctions
import ChessData


K_calibration_matrix = np.loadtxt(ChessData.project_folder_path + "./datos/K.txt")
dist_coeffs = np.zeros((5, 1))


#------------------Helper Functions
def GetProjectionMatrix(corners_real_world, corners_image):

    #----Get homography per frame
    corners_image = np.array([
        corners_image[45], #bottom left
        corners_image[0],  #top left
        corners_image[8],  #top right
        corners_image[53]  #bottom right
    ])
    
    Homography = HelperFunctions.GetHomographyDLT(corners_real_world, corners_image)
    
    K_inv_Homography = np.linalg.inv(K_calibration_matrix) @ Homography
    scale = 2 / (np.linalg.norm(K_inv_Homography[:, 0]) + np.linalg.norm(K_inv_Homography[:, 1]))
    K_inv_Homography = scale * K_inv_Homography #we use the scale to normalize

    t = K_inv_Homography[:, 2]
    r1 = K_inv_Homography[:, 0]
    r2 = K_inv_Homography[:, 1]

    Translation_Vector = np.array([[t[0]], [t[1]], [t[2]]])

    #----Rotation Matrix
    rotation_vectors = np.column_stack((r1, r2))
    U, S, Vt = np.linalg.svd(rotation_vectors, full_matrices=False)
    closest_orthogonal_matrix = U @ Vt
    r1_corrected = closest_orthogonal_matrix[:, 0]
    r2_corrected = closest_orthogonal_matrix[:, 1]
    r3_corrected = np.cross(r1_corrected, r2_corrected)
    Rotation_Matrix = np.column_stack((
        r1_corrected,
        r2_corrected,
        r3_corrected
    ))

    return(Rotation_Matrix, Translation_Vector)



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

    #------Get projection matrix per frame
    Rotation_Matrix, Translation_Matrix = GetProjectionMatrix(ChessData.chess_corners_real_world, chess_corners_image)

    #------------------Draw Axis
    Rotation_Vector_wc, _ = cv2.Rodrigues(Rotation_Matrix)
    cv2.drawFrameAxes(current_frame, K_calibration_matrix, dist_coeffs, Rotation_Vector_wc, Translation_Matrix, length=8, thickness=3)


    #------Add frame to video
    video.write(current_frame)


#------------------Save Data
video.release()
print("-----------video 4 generated!")