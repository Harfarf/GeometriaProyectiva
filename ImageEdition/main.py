import cv2
import matplotlib.pyplot as plt
import numpy as np


#------------------Logo Data
project_folder_path = "./GeometriaProyectiva/ImageEdition"
logo = cv2.imread(project_folder_path + "resources/Apollo_11_Launch.jpg", cv2.IMREAD_COLOR)
logo = cv2.cvtColor(logo, cv2.COLOR_BGR2RGB)

logoHeight, logoWidth, _ = logo.shape
logoCenter = (logoWidth/2, logoHeight/2)
radiansToRotate = np.deg2rad(45)

#------------------Functions
def ApplyTranslationMatrix(Tx,Ty):
    TranslationMatrix = np.array([
        [1, 0, Tx],
        [0, 1, Ty],
        [0, 0, 1]
    ])
    return TranslationMatrix

def ApplyRotationMatrix(alpha):
    RotationMatrix = np.array([
        [np.cos(alpha), -np.sin(alpha), 0],
        [np.sin(alpha), np.cos(alpha), 0],
        [0, 0, 1]
    ])
    return RotationMatrix


#------------------Generate Homography
T1 = ApplyTranslationMatrix(-logoCenter[0],-logoCenter[1])
T2 = ApplyRotationMatrix(radiansToRotate)
T3 = ApplyTranslationMatrix(logoCenter[0],logoCenter[1])
FinalMatrix = T3 @ T2 @ T1


#------------------Rotate Image with WarpPerspective
logoRotated = cv2.warpPerspective(
    logo, 
    FinalMatrix, 
    (logoWidth, logoHeight)
)


#--------------------Forward
logoForward = np.zeros_like(logo)

for row in range(logoHeight):
    for column in range(logoWidth):
        x,y,w = FinalMatrix @ np.array([column, row, 1])
        new_column = np.round(x/w).astype(int) #convert to Euclidean
        new_row = np.round(y/w).astype(int)

        if 0 < new_row < logoHeight and 0 < new_column < logoWidth:
            logoForward[new_row, new_column] = logo[row, column]


#--------------------Backward
logoBackward = np.zeros_like(logo)
logoBackwardHeight, logoBackwardWidth, _ = logo.shape

for row in range(logoBackwardHeight):
    for column in range(logoBackwardWidth):
        x,y,w = np.linalg.inv(FinalMatrix) @ np.array([column, row, 1])
        new_column = np.round(x/w).astype(int) #convert to Euclidean
        new_row = np.round(y/w).astype(int)

        if 0 < new_row < logoBackwardHeight and 0 < new_column < logoBackwardWidth:
            logoBackward[row, column] = logo[new_row, new_column]




#------------------Print/Show
plt.subplot(2, 2, 1)
plt.imshow(logo)
plt.title("Imagen")

plt.subplot(2, 2, 2)
plt.imshow(logoRotated)
plt.title("Imagen Rotated")

plt.subplot(2, 2, 3)
plt.imshow(logoForward)
plt.title("Imagen Forward")

plt.subplot(2, 2, 4)
plt.imshow(logoBackward)
plt.title("Imagen Backward")

plt.show()