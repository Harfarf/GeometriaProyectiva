import cv2
import matplotlib.pyplot as plt
import numpy as np


#-------------------- Load Images
project_folder_path = "./GeometriaProyectiva/ImageEdition"
cb_img = cv2.imread(project_folder_path + "/resources/checkerboard_18x18.png", cv2.IMREAD_UNCHANGED)
logo = cv2.imread(project_folder_path + "/resources/logo.jpg", cv2.IMREAD_COLOR)
apollo = cv2.imread(project_folder_path + "/resources/Apollo_11_Launch.jpg", cv2.IMREAD_COLOR)


#-------------------- Create Image & Draw Shapes
def create_image():
    img = np.zeros((200, 300, 3), dtype=np.uint8)
    cv2.circle(img, (150, 100), 60, (0, 255, 0), -1)

    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.show()


#-------------------- Display Images
def display_images():
    plt.imshow(cb_img, cmap="gray")
    plt.show()

    cv2.imshow("checkerboard", cb_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


#-------------------- Modify Pixel Values
def modify_pixels():
    cb_mod = cb_img.copy()
    cb_mod[cb_mod == 255] = 100
    cb_mod[0:6, 0:6] = 200

    plt.imshow(cb_mod, cmap="pink", vmin=0, vmax=255)
    plt.show()


#-------------------- Save Modified Images
def save_images():
    logo_modified = logo.copy()
    logo_rgb = cv2.cvtColor(logo_modified, cv2.COLOR_BGR2RGB)

    plt.subplot(1, 2, 1)
    plt.imshow(logo_rgb)

    plt.subplot(1, 2, 2)
    plt.imshow(logo_rgb)
    plt.show()

    cv2.imwrite("logo_modified.png", logo_modified)


#-------------------- Extract Color Channels
def extract_channels():
    blue = logo[:, :, 0]

    plt.imshow(blue, cmap="gray", vmin=0, vmax=255)
    plt.show()

    b, g, r = cv2.split(logo)
    print(b, g, r)


#-------------------- Select Image Region (ROI)
def select_region():
    x, y, width, height = cv2.selectROI("Select a region", apollo)
    region = apollo[y:y+height, x:x+width]

    print("Selected dimensions:", x, y, width, height)

    plt.imshow(cv2.cvtColor(region, cv2.COLOR_BGR2RGB))
    plt.show()


#-------------------- Resize & Flip Images
def resize_flip():
    resized = cv2.resize(apollo, None, fx=2, fy=2)
    fixed_size = cv2.resize(apollo, (100, 300))
    flipped = cv2.flip(apollo, 1)


#-------------------- Main
def main():
    create_image()
    # display_images()
    # modify_pixels()
    # save_images()
    # extract_channels()
    # select_region()
    # resize_flip()


if __name__ == "__main__":
    main()