import cv2
import matplotlib.pyplot as plt
import numpy as np

import HelperFunctions
import ChessData



#------------------Apply Matrixes to get extrinsic parameters
Homography = HelperFunctions.GetHomographyDLT(ChessData.chess_corners_image, ChessData.chess_corners_real_world)
K_calibration_matrix = np.loadtxt(ChessData.project_folder_path+"./datos/K.txt")

K_inv_Homography = np.linalg.inv(K_calibration_matrix) @ Homography
scale = 2 / (np.linalg.norm(K_inv_Homography[:, 0]) + np.linalg.norm(K_inv_Homography[:, 1]))
K_inv_Homography = scale * K_inv_Homography #we use the scale to normalize

t = K_inv_Homography[:, 2]
r1 = K_inv_Homography[:, 0]
r2 = K_inv_Homography[:, 1]
r3 = np.cross(r1, r2)

Translation_Vector_wc = np.array([[t[0]], [t[1]], [t[2]]])
Rotation_Matrix_wc = np.column_stack((r1, r2, r3))

#------Check if Rotation_Matrix_wc is a real Rotation Matrix


#------------------Corrected Rotation Matrix
Rotation_Vector_wc, _ = cv2.Rodrigues(Rotation_Matrix_wc)


#------------------Draw Axis
dist_coeffs = np.zeros((5, 1))
cv2.drawFrameAxes(ChessData.frame1, K_calibration_matrix, dist_coeffs, Rotation_Vector_wc, Translation_Vector_wc, length=3, thickness=2)

#------------------Visualize Result
plt.imshow(ChessData.frame1)
plt.show()