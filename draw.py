import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3), dtype='uint8') # creates a blank black image of size 500x500 pixels. The 3 is for the three color channels (B, G, R). dtype='uint8' means that the pixel values will be in the range of 0 to 255 (8-bit unsigned integers).
cv.imshow('Blank', blank)

# Paint the img a certain color
blank[:] = 0,255,0 # [:] means all the pixels in the image. it's colored with BGR values
cv.imshow('Green', blank)

blank[200:300, 300:400] = 0,0,255 # colors a specific region of the image (from row 200 to 300 and column 300 to 400)
cv.imshow('Red', blank)

# Drawing a Rectangle
cv.rectangle(blank, (0,0), (250,500), (255,0,0), thickness=cv.FILLED) # draws a rectangle on the image. The rectangle starts at the top-left corner (0,0) and ends at (250,500). 
cv.imshow('Rectangle', blank)

cv.rectangle(blank, (0,0), (blank.shape[1]//2, blank.shape[0]//2), (0,255,0), thickness=cv.FILLED) # draws a rectangle on the image using the dimensions of the image. blank.shape[1] is the width of the image, and blank.shape[0] is the height of the image. The rectangle starts at the top-left corner (0,0) and ends at the center of the image (blank.shape[1]//2, blank.shape[0]//2).
cv.imshow('Rectangle', blank)

# Drawing a Circle
cv.circle(blank, (blank.shape[1]//2, blank.shape[0]//2), 40, (0,0,255), thickness=-1) # The circle is centered at the center of the image (blank.shape[1]//2, blank.shape[0]//2) and has a radius of 40 pixels. -1 or cv.FILLED means that the circle will be filled with the specified color (0,0,255) which is red in BGR format.
cv.imshow('Circle', blank)

# Drawing a Line
cv.line(blank, (0,0), (blank.shape[1]//2, blank.shape[0]//2), (255,255,255), thickness=3) # draws a line from the top-left corner of the image (0,0) to the center of the image (blank.shape[1]//2, blank.shape[0]//2).
cv.imshow('Line', blank)

# Writing Text on an Image
cv.putText(blank, 'Hello', (255,255), cv.FONT_HERSHEY_TRIPLEX, 1.0, (0,255,255), thickness=2) # writes the text 'Hello' on the image at the position (255,255). The font scale is 1.0
cv.imshow('Text', blank)

cv.waitKey(0)