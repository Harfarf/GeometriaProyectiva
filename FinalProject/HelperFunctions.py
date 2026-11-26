import numpy as np
import ChessData


#------------------Cleaner prints: without scientific notation & up to 10 decimals
np.set_printoptions(suppress=True, precision=10)




#------------------Get Homography between 2 coordinate systems
def GetHomographyDLT(sourcePoints, destinationPoints):

    if len(sourcePoints) != len(destinationPoints) or len(sourcePoints) < 4:
        raise ValueError("A min of 4 point pairs are required")


    #build A matrix: two rows per point correspondence
    A = []

    for (ua, va), (ub, vb) in zip(sourcePoints, destinationPoints):
        A.append([ua, va, 1,  0,  0,  0, -ua*ub, -va*ub, -ub])
        A.append([ 0,  0,  0, ua, va, 1, -ua*vb, -va*vb, -vb])

    A = np.array(A)

    #apply SVD
    U, S, Vt = np.linalg.svd(A) #returns the transpose of V

    #take the last row of Vt (last column of V)
    h = Vt[-1]

    #reshape into a 3x3 matrix
    H = h.reshape(3, 3)

    #normalize so H[2, 2] = 1 (only if is not 0)
    if H[2, 2] != 0:
        H = H / H[2, 2]

    return H

#------------------Apply Homography to a passed point
def ApplyHomographyToPoints(points, HomographyToApply):
    transformed_points = []

    for point in points:
        x, y, w = HomographyToApply @ np.array([point[0], point[1], 1]) #convert to Proyective

        new_x = int(np.round(x / w)) #round and convert to Euclidean
        new_y = int(np.round(y / w))

        transformed_points.append([new_x, new_y])

    return np.array(transformed_points, dtype=np.int32)




#------------------Get Pose (Tcw)
def GetExtrinsicParameters(corners_real_world, corners_image):

    #----Get homography per frame
    corners_image = np.array([
        corners_image[45], #bottom left
        corners_image[0],  #top left
        corners_image[8],  #top right
        corners_image[53]  #bottom right
    ])
    
    Homography = GetHomographyDLT(corners_real_world, corners_image)
    
    K_inv_Homography = np.linalg.inv(ChessData.K_calibration_matrix) @ Homography
    scale = 2 / (np.linalg.norm(K_inv_Homography[:, 0]) + np.linalg.norm(K_inv_Homography[:, 1]))
    K_inv_Homography = scale * K_inv_Homography #we use the scale to normalize

    t = K_inv_Homography[:, 2]
    r1 = K_inv_Homography[:, 0]
    r2 = K_inv_Homography[:, 1]

    Translation_Vector = np.array([[t[0]], [t[1]], [t[2]]])

    #----Rotation Matrix - using SVD
    rotation_vectors = np.column_stack((r1, r2))
    U, S, Vt = np.linalg.svd(rotation_vectors, full_matrices=False)
    closest_orthogonal_matrix = U @ Vt #3rows × 2columns
    r1_corrected = closest_orthogonal_matrix[:, 0]
    r2_corrected = closest_orthogonal_matrix[:, 1]
    r3_corrected = np.cross(r1_corrected, r2_corrected)
    Rotation_Matrix = np.column_stack((
        r1_corrected,
        r2_corrected,
        r3_corrected
    ))

    return(Rotation_Matrix, Translation_Vector)

#------------------Apply Projection Matrix to a passed point
def Project3DPointsToImage(points, rotationMatrix, translationVector):
    transformed_points = []

    for point in points:
        u, v, w = ChessData.K_calibration_matrix @ ((rotationMatrix @ point) + translationVector.reshape(3)) #U = K*(R * Pw + t)
        new_u = u / w #convert to Euclidean
        new_v = v / w
        transformed_points.append([new_u, new_v])

    return np.array(transformed_points, dtype=np.int32).reshape(-1, 1, 2)
