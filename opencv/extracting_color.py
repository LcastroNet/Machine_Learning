import numpy as np
import cv2

while True:

    #loading image by path 
    img = cv2.imread("Blueberry.jpg");


    #Convertin from rgb to hsv
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    #DEFINE LOWER AND UPPER HSV BOUNDS EXAMPLE FOR BLUE
    lower_color = np.array([100, 150, 50])
    upper_color = np.array([102, 3, 252])

    # Create a binary mask (white for target color, black for everything else)
    mask = cv2.inRange(hsv, lower_color, upper_color)
    

    # Extract the color into a new mat numpy mat numpy array with black background

    extract = cv2.bitwise_and(img, img, mask=mask)

    cv2.imshow("Extract", extract);

        # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cv2.destroyAllWindows();
