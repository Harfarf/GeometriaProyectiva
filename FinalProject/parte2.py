import cv2
import matplotlib.pyplot as plt
import numpy as np



#------------------Image Data
project_folder_path = "./GeometriaProyectiva/FinalProject"
frame1 = cv2.imread(project_folder_path + "/datos/imagenes/img_001.jpg", cv2.IMREAD_COLOR)
frame_height, frame_width, _ = frame1.shape

chess_cell_size = 4
chess_dimensions = (9, 6) #is not squares is internal corners
chess_width = chess_cell_size * (chess_dimensions[0] - 1) # X axis
chess_height = chess_cell_size * (chess_dimensions[1] - 1) # Y axis

purple_color = (180, 50, 180) #bgr
orange_color = (0, 165, 255) #bgr



#------------------Helper Functions
def ApplyHomographyToPoints(points, HomographyToApply):
    transformed_points = []

    for point in points:
        x, y, w = HomographyToApply @ np.array([point[0], point[1], 1]) #convert to proyective

        new_x = int(np.round(x / w)) #round y paso a euclidean
        new_y = int(np.round(y / w))

        transformed_points.append([new_x, new_y])

    return np.array(transformed_points, dtype=np.int32)



#------------------Generate Chess Arrays
chess_corners_real_world = np.array([
    [0, 0],
    [0, chess_height],
    [chess_width, chess_height],
    [chess_width, 0]
])


#------------------Paint Square in Video
codec = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter(
    project_folder_path + "/resultados/parte2.mp4",
    codec,
    30,
    (frame_width, frame_height)
)

for i in range(1,735):
    frame_name = project_folder_path + f"/datos/imagenes/img_{i:03d}.jpg"
    current_frame = cv2.imread(frame_name)

    #------Get chess board corners per frame
    corners_found, chess_corners_image = cv2.findChessboardCorners(current_frame, chess_dimensions)
    #cv2.drawChessboardCorners(current_frame, chess_dimensions, chess_corners_image, corners_found)

    if not corners_found:
        video.write(current_frame)
        continue

    chess_corners_image = np.array([
        chess_corners_image[45], #bottom left
        chess_corners_image[0],  #top left
        chess_corners_image[8],  #top right
        chess_corners_image[53]  #bottom right
    ])

    #------Generate Homography #TODO: not use findhomography??
    Homography, _ = cv2.findHomography(chess_corners_real_world, chess_corners_image, cv2.RANSAC)
    Homography = Homography / Homography[2, 2]

    #------Generate Squares per frame
    square_real_world = np.array([
        [0, 0],
        [8, 0],
        [8, 8],
        [0, 8]
    ])
    square_in_image = ApplyHomographyToPoints(square_real_world, Homography)
    cv2.drawContours(
        current_frame, [square_in_image],
        -1, orange_color, 3
    )

    square2_real_world = np.array([
        [2, 2],
        [10, 2],
        [10, 10],
        [2, 10]
    ])
    square2_in_image = ApplyHomographyToPoints(square2_real_world, Homography)
    cv2.drawContours(
        current_frame, [square2_in_image],
        -1, purple_color, 3
    )

    #------Add frame to video
    video.write(current_frame)

video.release()

print("done")