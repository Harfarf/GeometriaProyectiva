import numpy as np
import matplotlib.pyplot as plt
import cv2


#------------------Logo Data
img_logo = cv2.imread("./GeometriaProyectiva/img/u-tad-logo.jpg")
img_logo = cv2.cvtColor(img_logo, cv2.COLOR_BGR2RGB)
img_frame1 = cv2.imread("./GeometriaProyectiva/img/frames/frame_001.jpg")
img_frame1 = cv2.cvtColor(img_frame1, cv2.COLOR_BGR2RGB)

alto_logo, ancho_logo, _ = img_logo.shape
alto_frame1, ancho_frame1, _ = img_frame1.shape

matriz_puntos_porteria = np.loadtxt("./GeometriaProyectiva/img/pts_porteria.txt")


#------------------Obtener Homografia para Frame 1
esquinas_logo = np.array(([0,0],[ancho_logo,0],[ancho_logo,alto_logo],[0, alto_logo]))
esquinas_porteria = np.array(matriz_puntos_porteria[0:4,0:2])
Homografia, _ = cv2.findHomography(esquinas_logo, esquinas_porteria, cv2.RANSAC)

#------------------Aplicar la Homografia a 1 Frame
img_logo_en_porteria = cv2.warpPerspective(img_logo, Homografia, (ancho_frame1, alto_frame1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))


#------------------Representar el Logo tras aplicar la homografia
plt.imshow(img_logo_en_porteria)
plt.show()

#------------------Representar la superposicion de ambdas imagenes
img_resultado = cv2.addWeighted(img_frame1,1,img_logo_en_porteria,0.75,0)
plt.imshow(img_resultado)
plt.show()

#------------------Aplicar a video, multiples Frames
codec = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter("video.mp4", codec, 30, (ancho_frame1, alto_frame1))
img_logo = cv2.cvtColor(img_logo, cv2.COLOR_BGR2RGB)


for i in range(1,130):

    y_inicio = (i - 1) * 2
    y_final = y_inicio + 2
    nombre_frame = f"./lab3_recursos/frames/frame_{i:03d}.jpg"
    frame_actual = cv2.imread(nombre_frame)
    esquinas_porteria = np.array(matriz_puntos_porteria[0:4,y_inicio:y_final])
    
    #Recalculamos la homografia para cada frame por que la camara se mueve, si la posicion relativa (rotacion o traslacion de alguno de los planos) 
    # entre los planos (camara y porteria) varia la homografia debe ser recalculada
    Homografia_por_frame, _ = cv2.findHomography(esquinas_logo, esquinas_porteria, cv2.RANSAC)
    frame_logo_en_porteria = cv2.warpPerspective(img_logo, Homografia_por_frame, (ancho_frame1, alto_frame1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
    frame_resultado = cv2.addWeighted(frame_actual,1,frame_logo_en_porteria,0.75,0)
    video.write(frame_resultado)

video.release()