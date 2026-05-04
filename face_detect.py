import cv2 as cv

cv.namedWindow('Image') 
cv.moveWindow('Image', 100, 100)
img = cv.imread('Photos/dirtywork.jpg')
cv.imshow('Image', img)

gray =cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

haar_cascade = cv.CascadeClassifier('haar_face.xml') # we're storing the classifier we downloaded in the haar_cascade variable. 

faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6) # this will detect the faces in the grayscale image we stored in the gray variable. scaleFactor is used to specify how much the image size is reduced at each image scale. minNeighbors is used to specify how many neighbors each candidate rectangle should have to retain it. this will detect the face and return the coordinates of the rectangle that contains the face to the faces_rect variable.

print(f'Number of faces found = {len(faces_rect)}')

for (x,y,w,h) in faces_rect: # this will loop through the coordinates of the rectangles that contain the faces and draw a rectangle around the face in the original image. x and y are the coordinates of the top-left corner of the rectangle, w is the width of the rectangle, and h is the height of the rectangle.
    cv.rectangle(img, (x,y), (x+w,y+h), (0,255,0), thickness=2) # this will draw a rectangle around the face in the original image. (x,y) is the top-left corner of the rectangle, (x+w,y+h) is the bottom-right corner of the rectangle, (0,255,0) is the color of the rectangle in BGR format (green in this case), and thickness=2 is the thickness of the rectangle.

cv.imshow('Detected Faces', img)


cv.waitKey(0)