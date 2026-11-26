import numpy as np
import matplotlib.pyplot as plt
import cv2


#------------------Logo & Frame Data
project_folder_path = "./GeometriaProyectiva/VideoEdition"
img_logo = cv2.imread(project_folder_path+"/resources/u-tad-logo.jpg")
img_logo = cv2.cvtColor(img_logo, cv2.COLOR_BGR2RGB)
img_frame1 = cv2.imread(project_folder_path+"/resources/frames/frame_001.jpg")
img_frame1 = cv2.cvtColor(img_frame1, cv2.COLOR_BGR2RGB)

alto_logo, ancho_logo, _ = img_logo.shape
alto_frame1, ancho_frame1, _ = img_frame1.shape

matriz_puntos_porteria = np.loadtxt(project_folder_path+"/resources/pts_porteria.txt")


#------------------Compute Homography for the First Frame
esquinas_logo = np.array(([0,0],[ancho_logo,0],[ancho_logo,alto_logo],[0, alto_logo]))
esquinas_porteria = np.array(matriz_puntos_porteria[0:4,0:2])
Homografia, _ = cv2.findHomography(esquinas_logo, esquinas_porteria, cv2.RANSAC)


#------------------Warp Logo to Match the Goal's Perspective
img_logo_en_porteria = cv2.warpPerspective(img_logo, Homografia, (ancho_frame1, alto_frame1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))


#------------------Display Transformed Logo and Overlay
plt.imshow(img_logo_en_porteria)
plt.show()

img_resultado = cv2.addWeighted(img_frame1,1,img_logo_en_porteria,0.75,0)
plt.imshow(img_resultado)
plt.show()


#------------------Apply Transformation to All Video Frames
codec = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter("video.mp4", codec, 30, (ancho_frame1, alto_frame1))
img_logo = cv2.cvtColor(img_logo, cv2.COLOR_RGB2BGR)

for i in range(1,130):

    y_inicio = (i - 1) * 2
    y_final = y_inicio + 2
    nombre_frame = project_folder_path + f"/resources/img_{i:03d}.jpg"
    frame_actual = cv2.imread(nombre_frame)
    esquinas_porteria = np.array(matriz_puntos_porteria[0:4,y_inicio:y_final])

    # Recalculate homography for each frame to account for camera movement
    Homografia_por_frame, _ = cv2.findHomography(esquinas_logo, esquinas_porteria, cv2.RANSAC)
    frame_logo_en_porteria = cv2.warpPerspective(img_logo, Homografia_por_frame, (ancho_frame1, alto_frame1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
    frame_resultado = cv2.addWeighted(frame_actual,1,frame_logo_en_porteria,0.75,0)
    video.write(frame_resultado)

video.release()