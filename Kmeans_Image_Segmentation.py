import cv2
import numpy as np



while True:

    #Load image as Numpy array (BGR FORMAT)
    img = cv2.imread("Blueberry.jpg");
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV);

    # Reshape the image into a 2D array of pixels (N_pixels, 3) and convert to float32
    pixel_values = img.reshape((-1, 3))
    pixel_values = np.float32(pixel_values);

    #Define stopping criteria (Type, max_iter, epsilon)
    #Stop after 100 iteration or when cluster center move less than 0.2
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.2)

    # Run kmeans clutering 
    k = 4 # Number of  color segments
    _, labels, centers = cv2.kmeans(
        data=pixel_values,
        K=k,
        bestLabels=None,
        criteria=criteria,
        attempts=10,
        flags=cv2.KMEANS_RANDOM_CENTERS
    )

    # Convert cluster center back to 8 bit unsigned itegers (0-255)
    centers=np.uint8(centers);

    # Map each pixels label to its corresponding center color
    segment_data = centers[labels.flatten()]

    # Reshape back to the original image dimensions
    segment_image = segment_data.reshape(img.shape)


    cv2.imshow('segment_image',segment_image);

        # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release();
cv2.destroyAllWindows();