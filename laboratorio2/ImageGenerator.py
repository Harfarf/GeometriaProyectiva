import numpy as np
import matplotlib.pyplot as plt
import cv2



#crea una imagen negra y dibuja un círculo verde en el centro
img = np.zeros((200, 300, 3), dtype=np.uint8)
cv2.circle(img, (150, 100), 60, (0, 255, 0), -1)

plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.show()
#plt.close('all')