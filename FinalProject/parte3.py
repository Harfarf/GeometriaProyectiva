import cv2
import matplotlib.pyplot as plt
import numpy as np

import HelperFunctions
import ChessData



Identity_Matrix = np.array([
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1]
])


#------------------Apply Matrixes to get extrinsic parameters
Homography = HelperFunctions.GetHomographyDLT(ChessData.chess_corners_real_world, ChessData.chess_corners_image)
K_calibration_matrix = ChessData.K_calibration_matrix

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
rotation_Matrix_Determinant = np.linalg.det(Rotation_Matrix_wc) #check determinant
orthonormal_check = np.transpose(Rotation_Matrix_wc) @ Rotation_Matrix_wc #check if orthonormality (orthogonal + normalized)

if not np.isclose(rotation_Matrix_Determinant, 1): #proper rotation, not a reflection
    print("Rotation_Matrix_wc is NOT a valid Rotation Matrix because its determinant is " + str(rotation_Matrix_Determinant) + " instead of 1")

if not np.allclose(orthonormal_check, Identity_Matrix): #perpendicular axis + norm 1
    print("Rotation_Matrix_wc is NOT a valid Rotation Matrix because R.T @ R is not the identity")

if np.isclose(rotation_Matrix_Determinant, 1) and np.allclose(orthonormal_check, Identity_Matrix):
    print("Rotation_Matrix_wc IS a valid Rotation Matrix")

#------------------Corrected Rotation Matrix
rotation_vectors = np.column_stack((r1, r2))
U, S, Vt = np.linalg.svd(rotation_vectors, full_matrices=False)
closest_orthogonal_matrix = U @ Vt
r1_corrected = closest_orthogonal_matrix[:, 0]
r2_corrected = closest_orthogonal_matrix[:, 1]
r3_corrected = np.cross(r1_corrected, r2_corrected)
Rotation_Matrix_wc_corrected = np.column_stack((
    r1_corrected,
    r2_corrected,
    r3_corrected
))

if np.isclose(np.linalg.det(Rotation_Matrix_wc_corrected), 1) and np.allclose(np.transpose(Rotation_Matrix_wc_corrected) @ Rotation_Matrix_wc_corrected, Identity_Matrix) :
    print("Rotation_Matrix_wc_corrected IS a valid rotation matrix")

#------------------Draw Axis
dist_coeffs = np.zeros((5, 1))
Rotation_Vector_wc, _ = cv2.Rodrigues(Rotation_Matrix_wc_corrected)
cv2.drawFrameAxes(ChessData.frame1, K_calibration_matrix, dist_coeffs, Rotation_Vector_wc, Translation_Vector_wc, length=8, thickness=3)

#------------------Visualize Result
plt.imshow(cv2.cvtColor(ChessData.frame1, cv2.COLOR_BGR2RGB))
plt.show()

#------------------Save Results
#save original extrinsic parameters
np.savetxt(ChessData.project_folder_path + "/resultados/parte3_1_R.txt", Rotation_Matrix_wc)
np.savetxt(ChessData.project_folder_path + "/resultados/parte3_1_t.txt", Translation_Vector_wc)

#save corrected extrinsic parameters
np.savetxt(ChessData.project_folder_path + "/resultados/parte3_2_R.txt", Rotation_Matrix_wc_corrected)
np.savetxt(ChessData.project_folder_path + "/resultados/parte3_2_t.txt", Translation_Vector_wc)

#save image
cv2.imwrite(ChessData.project_folder_path + "/resultados/parte3.png", ChessData.frame1)