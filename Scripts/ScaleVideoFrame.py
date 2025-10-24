import sys
sys.path.append(r"C:\Users\User\OneDrive\Desktop\workspace\OpenCv_Course")
import cv2 as cv
from Utils import scale

capture=cv.VideoCapture('./Datasets/Videos/video1.mp4')
while True:
    isTrue,frame=capture.read()
    frame_resized=scale.rescaleFrame(frame)
    cv.imshow("Video",frame)
    cv.imshow("Video Frame Resized",frame_resized)

    if cv.waitKey(11) & 0xFF ==ord('d'):
        break

capture.release()
cv.destroyAllWindows()