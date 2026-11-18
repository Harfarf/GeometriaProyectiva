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
    
    K_inv_Homography = np.linalg.inv(ChessData.K_calibration_matrix) @ Homography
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

    #------Get & Apply projection matrix per frame
    Rotation_Matrix, Translation_Vector = GetProjectionMatrix(ChessData.chess_corners_real_world, chess_corners_image)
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