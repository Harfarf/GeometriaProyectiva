import cv2
import matplotlib.pyplot as plt
import numpy as np

import ChessData


#------------------Cleaner prints: without scientific notation & up to 10 decimals
np.set_printoptions(suppress=True, precision=10)


#------------------Apply Homography to a passed point
def ApplyHomographyToPoints(points, HomographyToApply):
    transformed_points = []

    for point in points:
        x, y, w = HomographyToApply @ np.array([point[0], point[1], 1]) #convert to Proyective

        new_x = int(np.round(x / w)) #round and convert to Euclidean
        new_y = int(np.round(y / w))

        transformed_points.append([new_x, new_y])

    return np.array(transformed_points, dtype=np.int32)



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



#------------------Apply Projection Matrix to a passed point
def ApplyProjectionToPoints(points, rotationMatrix, translationVector):
    transformed_points = []

    for point in points:
        u, v, w = ChessData.K_calibration_matrix @ ((rotationMatrix @ point) + translationVector.reshape(3))
        new_u = u / w
        new_v = v / w
        transformed_points.append([new_u, new_v])

    return np.array(transformed_points, dtype=np.int32).reshape(-1, 1, 2)
