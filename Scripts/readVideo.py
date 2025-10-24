import cv2 as cv
capture=cv.VideoCapture('./Datasets/Videos/video1.mp4')
while True:
    isTrue,frame=capture.read()
    cv.imshow("Video",frame)
    if cv.waitKey(11) & 0xFF ==ord('d'):
        break

capture.release()
cv.destroyAllWindows()   