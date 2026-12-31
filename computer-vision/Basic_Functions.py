# Import OpenCV
import cv2 as cv

# Original
img = cv.imread('URFILEPATH') # Load pre-downloaded image and save in variable
cv.imshow('Cat', img)

# Grayscale (convert from color to gray)
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)  # Format- (img, color_conversion)
cv.imshow('Gray', gray)

# Blur (blur image and soften edges)
blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)  # Format- (img, kernel_size, borderType)
cv.imshow('Blur', blur)

# Edge Cascade (display only detected edges)
canny = cv.Canny(blur, 125, 175)  # Format- (img, threshold1, threshold2)
cv.imshow('Canny Edges', canny)

# Dilation (thicken edges)
dilated = cv.dilate(canny, (3,3), iterations=3)  # Format- (img, kernel_size, iterations)
cv.imshow('Dilated', dilated)

# Erosion (return thickened edges to original size)
eroded = cv.erode(dilated, (3,3), iterations=3)  # Format- (img, kernel_size, iterations)
cv.imshow('Eroded', eroded)

# Resize (change image size)
resized = cv.resize(img, (500,500), interpolation=cv.INTER_LINEAR)  # Format- (img, dimensions, interpolation)
cv.imshow('Resized', resized)

# Crop (capture portion of image)
cropped =  img[20:100, 50:100]  # Format- [x1:x2, y1:y2]
cv.imshow('Cropped', cropped)

cv.waitKey(0) # Wait until key press to close window