import cv2 
import numpy as np


cap = cv2.VideoCapture(0)



#Load the pretrained Haar Cascade face detector

frontal_face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
eye_cascade =cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_eye.xml"
)


while True:
# Capture frame from web cam
    ret, frame = cap.read();

    # Convert frame to grayscale
    Gray = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)


    # Detecte face from frame 
    faces = frontal_face_cascade.detectMultiScale(
        Gray, scaleFactor=1.3, minNeighbors=5,
        minSize=(60,60)
    )

    #For (X, y ) position in frame 
    #   Width & height of face in faces
    for x, y, w,h in faces:
        cv2.rectangle(frame, (x,y), (x + w, y + h), (255,0,0), 2)
        # Draw line around face
        
        roi_gray = Gray[
            y : y + h,
            x : x + w
        ]
        roi_color = frame[
            y : y + h,
            x : x + w
        ]

        #Detected eyes 
        eyes = eye_cascade.detectMultiScale(
            roi_gray, 
            scaleFactor=1.1,
            minNeighbors=10,
            minSize=(20, 20)
        )
        for ex, ey, ew, eh in eyes:
            cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)


    cv2.imshow("frame", frame)

    # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release();
cv2.destroyAllWindows();