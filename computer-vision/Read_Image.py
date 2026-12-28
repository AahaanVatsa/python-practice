# Import OpenCV
import cv2 as cv

img = cv.imread('URFILEPATH') # Load pre-downloaded image and save in variable
cv.imshow('Cat', img) # Show image in a window named "Cat"

cv.waitKey(0) # Wait until key press to close window
