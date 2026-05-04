import cv2 as cv

haar_cascade = cv.CascadeClassifier('haar_face.xml')

capture = cv.VideoCapture(0) # this will capture the video from the webcam. 0 is the default webcam, if you have multiple webcams, you can specify the index of the webcam you want to use.

while True:
    isTrue, frame = capture.read() # this will read the video frame by frame. isTrue is a boolean variable that will be True if the frame is read successfully, and False if there is an error. frame is the actual video frame that is read.

    if not isTrue: # this will check if the frame is read successfully. If it is not, it will break out of the loop and stop the video.
        break

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY) # this will convert the video frame to grayscale.

    faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6) # this will detect the faces in the grayscale video frame and return the coordinates of the rectangles that contain the faces to the faces_rect variable.

    print(f'Number of faces found = {len(faces_rect)}') # this will print the number of faces found in the video frame.

    for (x,y,w,h) in faces_rect: # this will loop through the coordinates of the rectangles that contain the faces and draw a rectangle around the face in the original video frame.
        cv.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), thickness=2) # this will draw a rectangle around the face in the original video frame. (x,y) is the top-left corner of the rectangle, (x+w,y+h) is the bottom-right corner of the rectangle, (0,255,0) is the color of the rectangle in BGR format (green in this case), and thickness=2 is the thickness of the rectangle.

    cv.imshow('Detected Faces', frame) # this will display the video with the detected faces.

    if cv.waitKey(20) & 0xFF==ord('d'): # this will wait for 20 milliseconds and check if the 'd' key is pressed. If it is pressed, it will break out of the loop and stop the video.
        break

capture.release()
cv.destroyAllWindows()