import sys
sys.path.append(r"C:\Users\User\OneDrive\Desktop\workspace\OpenCv_Course")
from Utils.scale import rescaleFrame
from Utils.scaleRes import changeResolution
import cv2 as cv

capture =cv.VideoCapture(0)

while True:
    isTrue,frame=capture.read()
    frame_resized=rescaleFrame(frame)
    resolution_changed=changeResolution(int(frame_resized.shape[1]),int(frame_resized.shape[0]),capture)
    cv.imshow("Original resized",frame)
  
    if cv.waitKey(11) & 0xFF ==ord('d'):
        break


capture.release()
cv.destroyAllWindows()    