
--------------------------------------------------
#-------------EJECUCIÓN DEL PROYECTO-------------
--------------------------------------------------
Cada script `parteX` puede ejecutarse de forma independiente.

Además, hay dos scripts auxiliares a los que hacen referencia los anteriores:

- **`ChessData`**: contiene los datos relacionados con las medidas de la imagen y del tablero.
- **`HelperFunctions`**: contiene funciones que se utilizan en varias ocasiones, evitando así la duplicación de código.

Por último, la carpeta `datos/` contiene los archivos externos necesarios para ejecutar el proyecto.



--------------------------------------------------
#-------------ESTRUCTURA DEL PROYECTO-------------
--------------------------------------------------

`----PARTE 1----`
Calculamos la Homografía (transformación que relaciona los puntos entre dos planos) entre el tablero y la imagen. Para ello, cogemos cuatro puntos del tablero (las esquinas) y sus correspondientes puntos en el plano de imagen, obtenidos mediante findChessboardCorners().

El orden de los vértices es en sentido horario empezando por la esquina inferior izquierda, ya que el eje de coordenadas del tablero tiene el eje Y hacia delante y el eje X hacia la derecha.

Para obtener la homografía comenzamos construyendo la matriz A añadiendo dos filas por cada pareja de puntos dada. 
Aplicamos el método SVD que descompone la matriz A en el producto de tres matrices: U,S,V transpuesta.
Cogemos la última fila de Vt y colocamos sus nueve elementos en una matriz 3x3, obteniendo así la homografía.

Para dibujar los cuadrados sobre la imagen, primero definimos las coordenadas de sus vértices en el sistema de referencia del tablero. A continuación, aplicamos la homografía generada previamente para obtener las coordenadas de esos vértices en el plano de imagen.
Por último, utilizamos cv2.drawContours() para pintar las uniones entre dichos vértices sobre la imagen final.

![Part 1](resultados/parte1_3.png)


`----PARTE 2----`
Utilizamos el mismo proceso que en la Parte 1 pero aplicándolo a cada frame del video que vamos a generar.

Para cada frame recalculamos la homografía. Esto es necesario porque, aunque las coordenadas de las esquinas en el sistema de referencia del tablero no cambian, sus coordenadas en el sistema de referencia de la imagen sí, debido al movimiento relativo de la cámara respecto al tablero.

Una vez obtenida la homografía correspondiente al frame, la aplicamos sobre los puntos definidos de las figuras a dibujar, y utilizamos nuevamente cv2.drawContours() para representarlas.

[View Part 2 video](resultados/parte2.mp4)


`----PARTE 3----`
A partir de la homografía calculada previamente y de la matriz de calibración K dada, obtenemos los parámetros extrínsecos de la cámara respecto al sistema de referencia del tablero: matriz de rotación y vector de traslación. Estos parámetros nos permiten transformar las coordenadas de puntos del tablero (mundo) al sistema de referencia de la cámara.

Comenzamos calculando los parámetros mediante la fórmula H=K[r1,r2,t]. Conociendo K, despejamos los parámetros multiplicando H por su inversa y aplicando un factor de escala. Así obtenemos t como vector traslación y r1 & r2 como las dos primeras columnas de la matriz rotación. Por último, obtenemos r3 calculando el producto vectorial entre ambos.

Comprobamos si la matriz de rotación obtenida es válida verificando que su determinante sea 1 y que (Rt * R) sea la matriz identidad. Aunque la primera condición se cumple, la segunda no.

Para corregirla, aplicamos SVD sobre las dos primeras columnas de la matriz de rotación y obtenemos la matriz ortogonal más cercana (R = U * Vt). A partir de estas dos columnas corregidas, construimos la tercera mediante el producto vectorial, obteniendo así una matriz de rotación válida.

Por último, utilizamos la función cv2.Rodrigues() para convertir la matriz de rotación corregida en un vector de rotación. Este, junto con el vector de traslación que ya teníamos, nos permite dibujar los ejes de coordenadas sobre la imagen.

![Part 3](resultados/parte3.png)


`----PARTE 4----`
Comenzamos definiendo los ocho vértices de un cubo en el sistema de referencia del tablero, estableciendo su tamaño como el doble del de una casilla.

A continuación, utilizamos un proceso similar al de la Parte 2, recorriendo todos los frames del vídeo y detectando las esquinas del tablero mediante cv2.findChessboardCorners().

Para cada frame, calculamos los parámetros extrínsecos siguiendo la misma fórmula utilizada en la Parte 3. Con estos valores calculamos las coordenadas de los vértices del cubo correspondientes al plano de imagen mediante la fórmula ([u, v, w] = K * (R * Punto + t)), y pasamos este punto obtenido a coordenadas euclídeas: (u,v).

Por último, agrupamos los vértices obtenidos para definir las seis caras del cubo y utilizamos cv2.drawContours() para dibujarlas. Añadimos cada frame al vídeo y, al terminar, lo guardamos.

[View Part 4 video](resultados/parte4.mp4)


`----PARTE 5----`
Utilizamos un proceso similar al de la Parte 4, recorriendo los frames del vídeo y detectando las esquinas del tablero mediante cv2.findChessboardCorners().

Para cada frame, calculamos los parámetros extrínsecos de la cámara a partir de las esquinas del tablero detectadas en la imagen, obteniendo así su pose respecto al sistema de referencia del tablero.

A continuación, representamos la pose de la cámara mediante un punto que indica su posición y una flecha que indica su dirección, utilizando matplotlib para crear la representación 3D.
Para calcular la posición de la cámara en el sistema de referencia del tablero, partimos de la fórmula (xc = R * xw + t) y la despejamos teniendo en cuenta que el centro de la cámara tiene coordenadas (0,0,0) en su propio sistema de referencia.
Por último, generamos cada frame de la representación 3D y lo añadimos al vídeo, que guardamos al terminar.

[View Part 5 video](resultados/parte5.mp4)

---
---

## REFERENCIAS

- `cv2.findHomography`: para comprobar los resultados de `GetHomographyDLT`.
- `cv2.drawChessboardCorners`: para comprobar la detección del tablero.
- `np.set_printoptions`: para mostrar los valores de forma más clara.
- [Cv2.Rodrigues](https://shimat.github.io/opencvsharp_docs/html/65a804ed-b1c1-be29-1b8a-84b9f2d2465e.htm): cómo aplicar `Cv2.Rodrigues`.
- [Figure.add_subplot](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.add_subplot.html): para crear el espacio de representación 3D.
- [OpenCV calib3d](https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html): para consultar la transformación entre los sistemas de referencia del mundo y de la cámara.

---

## LIMITACIONES

Se pueden usar NumPy, SciPy, matplotlib y las siguientes funciones de OpenCV:

- `imread`, `imwrite`, `imshow`, `waitKey` y `destroyAllWindows`.
- `split`, `merge` y `cvtColor`.
- `line`, `circle`, `rectangle`, `drawContours`, `putText`, `drawFrameAxes` y `Rodrigues`.
- La clase `VideoWriter`.
- `findChessboardCorners` y `drawChessboardCorners`.
- Las funciones definidas en `camera_calibration_show_extrinsics.py`.
