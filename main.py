import cv2

webcam = cv2.VideoCapture(0)

while True:
    ret,frame=webcam.read()

    if ret==True:
        cv2.imshow("Webcam",frame)
        key=cv2.waitKey(1) #wait one milisecond for the user to press a key
        if key==ord("q"): #if the user presses the "q" key, stop the loop
            break

webcam.release()
cv2.destroyAllWindows()