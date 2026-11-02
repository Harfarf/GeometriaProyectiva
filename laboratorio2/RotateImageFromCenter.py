import cv2
import matplotlib.pyplot as plt
import numpy as np


#------------------Logo Data
logo = cv2.imread("./GeometriaProyectiva/img/logo.jpg", cv2.IMREAD_COLOR)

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
""" logoMoved = cv2.warpPerspective(
    logo, 
    ApplyTranslationMatrix(-logoCenter[0],-logoCenter[1]), 
    (logoWidth, logoHeight)
)
logoRotated = cv2.warpPerspective(
    logoMoved,
    ApplyRotationMatrix(radiansToRotate),
    (logoWidth, logoHeight)
)
logoMovedFinal = cv2.warpPerspective(
    logoRotated, 
    ApplyTranslationMatrix(logoCenter[0],logoCenter[1]), 
    (logoWidth, logoHeight)
) """

T1 = ApplyTranslationMatrix(-logoCenter[0],-logoCenter[1])
T2 = ApplyRotationMatrix(radiansToRotate)
T3 = ApplyTranslationMatrix(logoCenter[0],logoCenter[1])
FinalMatrix = T3 @ T2 @ T1

logoFinal = cv2.warpPerspective(
    logo, 
    FinalMatrix, 
    (logoWidth, logoHeight)
)


#------------------Print/Show
plt.imshow(logoFinal)
plt.show()