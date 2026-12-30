# Import OpenCV and Numpy
import cv2 as cv
import numpy as np

# Display blank image (black)
blank = np.zeros((500, 500 , 3), dtype="uint8")  # Format- ((height,width, num_colors), img_datatype)
cv.imshow('Blank', blank)

# Paint entire image green and display
blank[:] = 0,255,0         # Select all pixels in the image and change color to green
cv.imshow('Green', blank)

# Draw rectangle
blank[:] = 0,0,0   # Set image to all black
cv.rectangle(blank, (0,0), (250,250), (255,0,0), thickness=cv.FILLED)  # Format- (img, point1, point2, rect_color, border_thickness)
cv.imshow('Rectangle', blank)

# Draw circle
blank[:] = 0,0,0   # Reset image to blank
cv.circle(blank, (250,250), 40, (0,0,255), thickness=cv.FILLED)  # Format- (img, center, radius, color, thickness)
cv.imshow('Circle', blank)

# Draw line
blank[:] = 0,0,0   # Reset image to blank
cv.line(blank, (0,0), (250,250), (255,255,255), thickness = 5)  # Format- (img, point1, point2, color, thickness)
cv.imshow('Line', blank)

# Write text
blank[:] = 255,255,255   # Set image to all white
cv.putText(blank, 'Hello', (225, 225), cv.FONT_HERSHEY_TRIPLEX, 1.0, (0,0,0), thickness=2)  # Format- (img, text, point, fontFace, fontScale, color, thickness)
cv.imshow('Text', blank)

cv.waitKey(0) # Wait until key press to close window(s)