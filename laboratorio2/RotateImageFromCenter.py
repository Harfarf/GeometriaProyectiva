import cv2
import matplotlib.pyplot as plt
import numpy as np


#------------------Logo Data
logo = cv2.imread("./GeometriaProyectiva/img/Apollo_11_Launch.jpg", cv2.IMREAD_COLOR)

logoHeight, logoWidth, _ = logo.shape
logoCenter = (logoWidth/2, logoHeight/2) # x: width, y: height
radiansToRotate = np.deg2rad(45)

#------------------Functions
def ApplyTranslationMatrix(Tx,Ty):
    TranslationMatrix = np.float32([
        [1, 0, Tx],
        [0, 1, Ty],
        [0, 0, 1]
    ])
    return TranslationMatrix

def ApplyRotationMatrix(alpha):
    RotationMatrix = np.float32([
        [np.cos(alpha), -np.sin(alpha), 0],
        [np.sin(alpha), np.cos(alpha), 0],
        [0, 0, 1]
    ])
    return RotationMatrix


#------------------Apply Functions
T1 = ApplyTranslationMatrix(-logoCenter[0],-logoCenter[1])
T2 = ApplyRotationMatrix(radiansToRotate)
T3 = ApplyTranslationMatrix(logoCenter[0],logoCenter[1])
FinalMatrix = T3 @ T2 @ T1

logoFinal = cv2.warpPerspective(
    logo, 
    FinalMatrix, 
    (logoWidth, logoHeight)
)


#--------------------Forward
logoForward = np.zeros_like(logo)

for fila in range(logoHeight):
    for columna in range(logoWidth):
        x,y,w = FinalMatrix @ np.array([columna, fila, 1])
        new_columna = np.round(x/w).astype(int)
        new_fila = np.round(y/w).astype(int)

        if 0 < new_fila < logoHeight and 0 < new_columna < logoWidth:
            logoForward[new_fila, new_columna] = logo[fila, columna]


#--------------------Backward
logoBackward = np.zeros_like(logo)
logoBackwardHeight, logoBackwardWidth, _ = logo.shape

for fila in range(logoBackwardHeight):
    for columna in range(logoBackwardWidth):
        x,y,w = np.linalg.inv(FinalMatrix) @ np.array([columna, fila, 1])
        new_columna = np.round(x/w).astype(int)
        new_fila = np.round(y/w).astype(int)

        if 0 < new_fila < logoBackwardHeight and 0 < new_columna < logoBackwardWidth:
            logoBackward[fila, columna] = logo[new_fila, new_columna]




#------------------Print/Show
plt.subplot(2, 2, 1)
plt.imshow(logo)
plt.title("Logo")

plt.subplot(2, 2, 2)
plt.imshow(logoFinal)
plt.title("Logo Rotated")

plt.subplot(2, 2, 3)
plt.imshow(logoForward)
plt.title("Logo Forward")

plt.subplot(2, 2, 4)
plt.imshow(logoBackward)
plt.title("Logo Backward")

plt.tight_layout()
plt.show()