import sys
sys.path.append(r"C:\Users\User\OneDrive\Desktop\workspace\OpenCv_Course")
import cv2 as cv
from Utils.scale import rescaleFrame

img=cv.imread("./Datasets/images/profile.jpg")
resizedImageFrame=rescaleFrame(img)
cv.imshow("original Frame",img)
cv.imshow("resized",resizedImageFrame)

cv.waitKey(0)




