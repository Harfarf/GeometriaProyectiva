import cv2

## numpy alto ancho), opencv al reves

#------------------show video by frames

img = cv2.imread("./GeometriaProyectiva/img/frames/frame_001.jpg")
alto, ancho, _ = img.shape

codec = cv2.VideoWriter_fourcc(*"avc1")
video = cv2.VideoWriter("video.mp4", codec, 30, (ancho, alto) )

for i in range(1,130):
    nombre = f"frames/frame_{i:03d}.jpg"
    frame = cv2.imread(nombre)
    video.write(frame)

video.release()


""" #------------------webcam record and save
img = cv2.imread("./GeometriaProyectiva/img/frames/frame_001.jpg")
alto, ancho, _ = img.shape
codec = cv2.VideoWriter_fourcc(*"mp4v")
videoWebcam = cv2.VideoWriter("videoWebcam.mp4", codec, 30, (ancho, alto) )
cap = cv2.VideoCapture(0)

while True:
    ok, frame = cap.read()
    if not ok:
        print("la cámara falla")
        break

    cv2.imshow("webcam",frame)

    videoWebcam.write(frame)

    if cv2.waitKey(15) != -1: #milliseconds
        break

cap.release
videoWebcam.release
 """
