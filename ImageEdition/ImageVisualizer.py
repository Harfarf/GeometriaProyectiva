import cv2
import matplotlib.pyplot as plt
import numpy as np


cb_img = cv2.imread("./GeometriaProyectiva/img/checkerboard_18x18.png", cv2.IMREAD_UNCHANGED)
logo = cv2.imread("./GeometriaProyectiva/img/logo.jpg", cv2.IMREAD_COLOR)

#-------------------- Print Image Array
#print(cb_img) #PRINT IMAGE PIXELS
#print(type(cb_img))


#-------------------- Show Image with CV2
""" cv2.imshow("ajedrez", cb_img)
cv2.waitKey(0)
cv2.destroyAllWindows() """

#-------------------- Show Image with Matplotlob
""" plt.imshow(cb_img, cmap="gray")
plt.show() """

#-------------------- Clone and modify an image color
""" cb_mod = cb_img.copy()
cb_mod[cb_mod == 255] = 100 #Finds every pixel with a value of 255 (normally white) and changes it to 100 (a darker grey)
cb_mod[0:6, 0:6] = 200 #Changes the pixels in the top-left corner of the image to 200
plt.imshow(cb_mod, cmap="pink", vmin=0, vmax=255)
plt.show() """

#-------------------- Save modified Image as new
""" logoModified = logo.copy()
plt.subplot(1, 2, 1) #to show multiple images so we only call #plt.show() once . · parameters: rows, columns, position
plt.imshow(logoModified[:,:,::-1]) #invert colors: cause is not rgb is bgr
logo_rgb = cv2.cvtColor(logoModified, cv2.COLOR_BGR2RGB) #if not cv2 has functions to swap colors
plt.subplot(1, 2, 2)
plt.imshow(logo_rgb)
plt.show()
#Save Images
cv2.imwrite("logo_azul.png", logoModified)
cv2.imwrite("logo_naranja.png", logo_rgb) """

#-------------------- Select specific colors in the image
""" blue = logo[:,:,0] # 0:blue 1:green, 2:red, 3:transparent
plt.imshow(blue, cmap="gray", vmin=0, vmax=255)
plt.show() """

""" b,g,r = cv2.split(logo)
print(b,g,r) """

""" azul = logo[:,:,2] < 80 #pixeles cuyo canal red sea <80
logo[azul, 3] = 50 #ponemos esos pixeles azules an tranparencia 50 """






#-------------------- Select part of an image
apollo = cv2.imread("./GeometriaProyectiva/img/Apollo_11_Launch.jpg", cv2.IMREAD_COLOR)

"""cohete = apollo[50:650, 500:720] #filas (y) luego columnas (x)
cv2.imshow("cohete",cohete)
cv2.waitKey(0)
cv2.destroyAllWindows() """

""" x, y, ancho, alto = cv2.selectROI("elige una zona", apollo)
bandera = apollo[y: y+alto, x: x+ancho]
print("Medidas Seleccionadas: ",x,y,ancho,alto)
plt.imshow(bandera)
plt.show() """




#-------------------- Resize / Flip
""" coheteModified = apollo.copy()
grande = cv2.resize(coheteModified,None,fx=2,fy=2)
fijo = cv2.resize(coheteModified, (100,300))
espejo = cv2.flip(coheteModified, 1) """

