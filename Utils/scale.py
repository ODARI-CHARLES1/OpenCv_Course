import cv2 as cv

def rescaleFrame(frame,scale=0.75):
    width=int(frame.shape[1] *scale)    #frame's width
    height=int(frame.shape[0] * scale)  #frame's height
    dimensions=(width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)


