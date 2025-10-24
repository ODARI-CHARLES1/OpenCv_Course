

def changeResolution(widht,height,capture):
    #only works for live videos
    capture.set(3,widht)
    capture.set(4,height)