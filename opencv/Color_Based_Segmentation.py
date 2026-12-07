import cv2
import numpy as np


#Load image as Numpy array (BGR FORMAT)

img = cv2.imread("");
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV);


#DEFINE Lower and upper bounds for blue using numpy array

#Google
data segmentation numpy and opencv