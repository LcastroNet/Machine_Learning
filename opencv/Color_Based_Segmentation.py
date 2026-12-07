import cv2
import numpy as np



while True:

    #Load image as Numpy array (BGR FORMAT)
    img = cv2.imread("Blueberry.jpg");
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV);


    #DEFINE Lower and upper bounds for blue using numpy array
    lower_blue = np.array([100, 150, 50])
    upper_blue = np.array([140, 255, 255])

    #Create a binary mask (255 for target pixels, 0 elsewhere)
    mask = cv2.inRange(hsv, lower_blue, upper_blue);

    #Apply the mask to extract the segmented region
    segmented = cv2.bitwise_and(img, img, mask=mask)

    cv2.imshow('hsv',hsv);
    cv2.imshow('segment', segmented);

        # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release();
cv2.destroyAllWindows();