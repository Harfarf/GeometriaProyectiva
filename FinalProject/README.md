
#-------------EJECUCIÓN DEL PROYECTO-------------
Cada script 'parteX' puede ejecutarse de forma independiente.
Hay 2 scripts auxiliares a los que estos hacen referencia: 'ChessData' que contiene los datos de las medidas de imagen y tablero, y 'HelperFunctions' que contiene funciones que son llamadas en multiples ocasiones para así evitar código duplicado.


#-------------ESTRUCTURA DEL PROYECTO-------------
----PARTE 1----
Calculamos la Homografía entre el tablero y la imagen. Para ello, cogemos cuatro puntos del tablero (las esquinas) y sus correspondientes puntos en el plano de imagen, obtenidos mediante findChessBoradCorners().

El orden de los vértices es en sentido horario empezando por la esquina inferior izquierda, ya que el eje de coordenadas del tablero tiene el eje Y hacia delante y el eje X hacia la derecha.

Para obtener la homografía comenzamos construyendo la matriz A añadiendo dos filas por cada pareja de puntos dada. 

Aplicamos el método SVD que descompone la matriz A en el producto de 3 matrices: U,S,V tanspuesta.

Cogemos la última fila de V transpuesta y colocamos sus nueve elementos en una matriz 3x3, obteniendo así la homografía.

Para dibujar los cuadrados sobre la imagen, primero definimos las coordenadas de sus vértices en el sistema de referencea del tablero. A continuación, aplicamos la homografía generada previamente para obtener las coordenadas de esos vértices en el plano de imagen.
Por último, utilizamos cv2.drawCountors() para pintar las uniones entre dichos vértices sobre la imagen final.



----PARTE 2----
Utilizamos el mismo proceso que en la Parte 1 pero aplicándolo a cada frame del video que vamos a generar.

Para cada frame recalculamos la homografía. Esto es necesario porque aunque las coordenadas de las esquinas en el sistema de referencia del tablero no cambian, sus coordenadas en el sistema de referencia de la imagen sí, debido al movimiento relativo de la cámara respecto al tablero.

Una vez obtenida la homografía correspondiente al frame, la aplicamos sobre los puntos definidos de las figuras a dibujar, y utilizamos nuevamente cv2.drawContours para representarlas.



----PARTE 3----


----PARTE 4----


----PARTE 5----



#-------------REFERENCIAS-------------
■ cv2.findHomography -> para comprobar los resultados de GetHomographyDLT
■ cv2.drawChessboardCorners -> para comprobar la detección del tablero
■ np.set_printoptions -> para printear valores más claros

■ https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.add_subplot.html







#------------------------------
Se pueden usar NumPy, SciPy, matplotlib y las siguientes funciones de OpenCV:
■ imread, imwrite, imshow, waitKey y destroyAllWindows.
■ split, merge y cvtColor.
■ line, circle, rectangle, drawContours, putText, drawFrameAxes y Rodrigues.
■ La clase VideoWriter.
■ findChessboardCorners y drawChessboardCorners.
■ Las funciones definidas en camera_calibration_show_extrinsics.py.






//-------------------
cuál es el plano que uso
POR QUE son esas coordenadas de los puntos
relacion teoria con practica
cuak es la homografia
por que cogemos los puntos en x ordern

PARTE2
explicar si calculamos la homografia en cada frame por qué. repito el mismo procedimiento que en la parte 1 pero lo calculo enc ad aframe porque xxxx

PARTE 3
CALCULAR LA POSE DE LA CAMARA. nos da la matriz intrinseca K tiene los parametros propios de la camara.s imepre son los mismos si la configuracion no cambia.
calculamos la extrinseca: donde esta con respecto al sistema de coordenadas de nuestro mundo


 estructura del proyecto, cómo ejecutar los 
scripts y las dependencias necesarias 