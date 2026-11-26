# Geometría Proyectiva

Repositorio dedicado a la realización de diferentes prácticas y proyectos relacionados con la **geometría proyectiva**, el procesamiento de imágenes y el procesamiento de vídeo mediante Python y OpenCV.

El repositorio está organizado en tres bloques principales:

---

## ESTRUCTURA DEL REPOSITORIO

### 1. Image Edition

Prácticas centradas en el procesamiento de imágenes y la aplicación de transformaciones geométricas.

Se incluyen ejemplos de:
- Creación y manipulación de imágenes.
- Transformaciones geométricas: traslación, rotación y homografía.
- Forward Mapping y Backward Mapping.
- Aplicación de transformaciones mediante `cv2.warpPerspective()`.
- Manipulación de píxeles, canales de color y regiones de interés (ROI).

Más información en [`Image Edition/README.md`](Image%20Edition/README.md).

---

### 2. Video Edition

Proyecto centrado en la aplicación de una homografía para proyectar el logotipo de U-Tad sobre una portería en un vídeo.

Para ello:
- Se calcula la homografía a partir de cuatro puntos correspondientes entre el logotipo y la portería.
- Se transforma el logotipo mediante `cv2.warpPerspective()`.
- Se combina la imagen transformada con cada frame utilizando `cv2.addWeighted()`.
- Se recalcula la homografía en cada frame para adaptarse al movimiento de la cámara.
- Se genera el vídeo final mediante `cv2.VideoWriter()`.

Más información en [`Video Edition/README.md`](Video%20Edition/README.md).

---

### 3. Final Project

Proyecto final en el que se aplican diferentes conceptos de geometría proyectiva y calibración de cámaras utilizando un tablero de ajedrez como sistema de referencia.

El proyecto está dividido en cinco partes:

- **Parte 1 – Homografía:** cálculo de la homografía entre el tablero y la imagen mediante el método DLT y descomposición SVD. Se utiliza para proyectar figuras geométricas sobre la imagen.
- **Parte 2 – Homografía en vídeo:** aplicación del proceso anterior a cada frame de un vídeo, recalculando la homografía para adaptarse al movimiento relativo de la cámara.
- **Parte 3 – Parámetros extrínsecos:** obtención de la matriz de rotación y el vector de traslación de la cámara a partir de la homografía y la matriz de calibración. Se corrige la matriz de rotación mediante SVD y se representan los ejes de coordenadas.
- **Parte 4 – Proyección de un cubo:** cálculo de la posición de los vértices de un cubo en el plano de imagen y representación de sus caras sobre cada frame del vídeo.
- **Parte 5 – Pose de la cámara:** cálculo y representación 3D de la posición y orientación de la cámara respecto al sistema de referencia del tablero.

Además, se incluyen los módulos auxiliares `ChessData` y `HelperFunctions`, así como la carpeta `datos/`, que contiene los archivos externos necesarios para ejecutar el proyecto.

Más información en [`Final Project/README.md`](Final%20Project/README.md).

---

## TECNOLOGÍAS UTILIZADAS

Los proyectos están desarrollados en Python y utilizan principalmente las siguientes bibliotecas:

- **NumPy:** operaciones matriciales y cálculos numéricos.
- **SciPy:** herramientas de cálculo científico.
- **Matplotlib:** visualización de imágenes y representaciones 3D.
- **OpenCV:** procesamiento de imágenes y vídeo, transformaciones geométricas y calibración de cámaras.

---

## ORGANIZACIÓN

La estructura general del repositorio es la siguiente:

```text
GeometriaProyectiva/
│
├── Image Edition/
│   ├── README.md
│   └── ...
│
├── Video Edition/
│   ├── README.md
│   └── ...
│
└── Final Project/
    ├── README.md
    ├── parte1.py
    ├── parte2.py
    ├── parte3.py
    ├── parte4.py
    ├── parte5.py
    ├── ChessData.py
    ├── HelperFunctions.py
    └── datos/
```

---

Cada carpeta contiene su propio README con información más detallada sobre la ejecución, los archivos y el funcionamiento de cada proyecto.