import cv2 as cv

# READING IMAGES
# img = cv.imread('Photos/winter.jpg')
# cv.imshow('Winter', img)
# cv.waitKey(0)  # 0 means wait indefinitely until a key is pressed

#READING VIDEOS
capture = cv.VideoCapture('Videos/1.mp4') # 0 means ure using ur webcam, 1,2... means other cams if u have more than 1 cam

while True:
    isTrue, frame = capture.read()  # capture.read() returns a boolean (isTrue) and the frame itself. isTrue will be True if the frame was read successfully, and False if there are no more frames to read (e.g., end of video).
    cv.imshow('Video', frame)

# (-215:Assertion failed) !_src.empty() in function 'cv::imshow' means that the frame is empty, which can happen if the video file cannot be read or if the end of the video is reached.
# the same error can occur in images if the file path is incorrect or the image cannot be loaded.

    if cv.waitKey(20) & 0xFF == ord('d'):  # wait for 20 ms and check if the 'd' key is pressed
        break

capture.release()  # release the video capture object
cv.destroyAllWindows()  # close all OpenCV windows