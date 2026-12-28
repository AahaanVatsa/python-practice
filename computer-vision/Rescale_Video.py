# Import OpenCV
import cv2 as cv

# Define function to rescale video frames
def rescaleFrame(frame, scale):
    width = int(frame.shape[1] * scale) # Multiply width by scale value
    height = int(frame.shape[0] * scale) # Multiply height by scale value
    
    dimensions = (width,height)
    
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA) # Return resized dimensions

# Open the default computer webcam
cap = cv.VideoCapture(0)

# Infinite loop to display all frames
while True:
    # Capture a frame
    ret, frame = cap.read()
    
    frame_rescaled = rescaleFrame(frame, 0.2) # Downscale original frame to 20 percent size

    # Check if frame was captured
    if not ret:
        print("Could not read frame")
        break

    # Display the webcam feed
    cv.imshow("Webcam", frame)
    cv.imshow("Webcam Resized", frame_rescaled) # Resized frame window

    # Press 'q' to exit
    if cv.waitKey(1) == ord('q'):
        break

# Release resources
cap.release()
cv.destroyAllWindows()
