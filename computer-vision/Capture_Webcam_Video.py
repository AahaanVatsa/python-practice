# Import OpenCV
import cv2 as cv

# Open default computer webcam
cap = cv.VideoCapture(0)

# Infinite loop to display webcam footage
while True:
    # Capture a frame
    ret, frame = cap.read()

    # Check if frame was captured
    if not ret:
        print("Could not read frame")
        break

    # Display the webcam feed
    cv.imshow("Webcam", frame)

    # Press 'q' to exit
    if cv.waitKey(1) == ord('q'):
        break

# Release resources
cap.release()
cv.destroyAllWindows()
