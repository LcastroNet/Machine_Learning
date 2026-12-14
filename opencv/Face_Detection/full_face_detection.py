import cv2 
import numpy as np


cap = cv2.VideoCapture(0)



#Load the pretrained Haar Cascade face detector
face_cascade = cv2.CascadeClassifier( cv2.data.haarcascades + "haarcascade_frontalface_default.xml")



while True:

    ret, frame = cap.read();
    Gray = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)


    # face detection from cascade 
    faces = face_cascade.detectMultiScale(
        Gray, 
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

# Extracting face from frame
    face = ''
    for (x,y,w,h) in faces:
        #crop the main frame to facial size

        cv2.rectangle(frame, (x,y), (x + w , y + h), (0, 255, 0), 2)

        # Create a frame of face size only
        face = frame[y : y + h, x : x + w]

        cv2.imshow("Face", face)
    
    cv2.imshow("frame", frame)

    # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release();
cv2.destroyAllWindows();