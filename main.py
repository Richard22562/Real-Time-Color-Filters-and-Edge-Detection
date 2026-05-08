import cv2
import numpy

def apply_color_filter(image,filter_type):
    filtered_image=image.copy()
    if filter_type=="Red_tint":
        filtered_image[:, :, 1]=0
        filtered_image[:, :, 0]=0
    elif filter_type=="Blue_tint":
        filtered_image[:, :, 1]=0
        filtered_image[:, :, 2]=0
    elif filter_type=="Green_tint":
        filtered_image[:, :, 0]=0
        filtered_image[:, :, 2]=0
    elif filter_type=="Sobel":
        Gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        sobel_x=cv2.Sobel(Gray_image,cv2.CV_64F,1,0,ksize=3)
        sobel_y=cv2.Sobel(Gray_image,cv2.CV_64F,0,1,ksize=3)
        abs_sobelx=cv2.convertScaleAbs(sobel_x)
        abs_sobely=cv2.convertScaleAbs(sobel_y)
        combined_sobel=cv2.bitwise_or(abs_sobelx, abs_sobely)
        filtered_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    elif filter_type=="Canny":
        Gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        Edges=cv2.Canny(Gray_image,100,200)
        filtered_image=cv2.cvtColor(Edges,cv2.COLOR_GRAY2BGR)
    return filtered_image
capture=cv2.VideoCapture(0)
if not capture.isOpened():
    print("Cannot open camera")
    exit()
else:
    filter_type="original"
    print("Press the keys to change the filter")
    print("r - Red tint")
    print("b - Blue tint")
    print("g - Green tint")
    print("s - Sobel")
    print("c - Canny")
    print("q - Quit")
while True:
    ret,frame=capture.read()
    if not ret:
        print("Failed to load frame")
        break
    filtered_image=apply_color_filter(frame,filter_type)
    cv2.imshow("Filtered image", filtered_image)
    key=cv2.waitKey(0) & 0xFF
    if key==ord('r'):
        filter_type="Red_tint"
    elif key==ord("b"):
        filter_type="Blue_tint"
    elif key==ord("g"):
        filter_type="Green_tint"
    elif key==ord("s"):
        filter_type="Sobel"
    elif key==ord("c"):
        filter_type="Canny"
    elif key==ord("q"):
        print("Exiting..")
        break
    else:
        print("Invalid Key")
capture.release()
cv2.destroyAllWindows()