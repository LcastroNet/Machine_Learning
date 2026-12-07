import cv2


cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read();


    # If frame is read correctly, ret is True
    if not ret:
        print("Error: Can't receive frame. Exiting...")
        break

    # Display the resulting frame in a window
    cv2.imshow('Webcam Feed', frame)

    # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release();
cv2.destroyAllWindows();