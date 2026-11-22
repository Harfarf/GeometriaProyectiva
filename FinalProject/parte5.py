import cv2
import matplotlib.pyplot as plt
import numpy as np

import ChessData
import HelperFunctions



#------------------Helper Functions
def DrawCameraPose(axes_graph, rotation_matrix, translation_vector):
    position = -(rotation_matrix.T @ translation_vector) #xc = R * xw + t
    direction = rotation_matrix.T @ np.array([0, 0, 1]) #lookAt camera vector in camera coordinate system * inverse rotation (cw) = direction in chessboard coordinates system (wc)

    axes_graph.scatter(*position, color='red', s=30)
    axes_graph.quiver(*position, *direction, color='blue', length=2, normalize=True)



#------------------Create 3D area and Axes graph
dots_per_inch = 100
space_3D = plt.figure(
    figsize=(ChessData.frame_width / dots_per_inch, ChessData.frame_height / dots_per_inch),
    dpi=dots_per_inch
)
axes_graph_3D = space_3D.add_subplot(111, projection="3d")
axes_graph_3D.set_xlim(0, 30)
axes_graph_3D.set_ylim(-20, 0)
axes_graph_3D.set_zlim(28, 40)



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
    if not corners_found: continue

    #------Get & paint camera pose
    Rotation_Matrix, Translation_Vector = HelperFunctions.GetExtrinsicParameters(ChessData.chess_corners_real_world, chess_corners_image) #ChessBoard coordinates → Camera coordinates (Tcw)
    DrawCameraPose(axes_graph_3D, Rotation_Matrix, Translation_Vector)

    #------Render the painted pose
    space_3D.canvas.draw()
    image = np.array(space_3D.canvas.buffer_rgba())[:, :, :3]

    #------Add frame to video
    video.write(image)


#------------------Save Data
video.release()
print("-----------video 5 generated!")