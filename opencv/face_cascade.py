import cv2
import numpy as np


#Load the pretrained Haar Cascade face detector
face_cascade = cv2.CascadeClassifier( cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

while True:
    #Read the image from file and convert to grayscale # ( Required for detection )
    img = cv2.imread('img/obama_face.jpg')
    Gray = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)



    #Face detection from cascade
    faces = face_cascade.detectMultiScale(
        Gray, 
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )


    # Draw bounding boxes around detected faces
    face = ''
    for (x,y, w, h) in faces:
        
        cv2.rectangle(img, (x,y), (x + w , y + h), (0, 255, 0), 2)

        #Create a frame of face only 
        face = img[y : y + h, x : x + w]

    cv2.imshow('face', face);
    cv2.imshow('frame', img);


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cv2.destroyAllWindows();