import cv2 as cv
import numpy as np

blank = np.zeros((400,400), dtype='uint8')

rectangle = cv.rectangle(blank.copy(), (30,30), (370,370), 255, thickness=-1) # creates a white rectangle on a black background. The rectangle starts at the top-left corner (30,30) and ends at the bottom-right corner (370,370). The thickness of -1 means that the rectangle will be filled with the color 255 (white in grayscale).
circle = cv.circle(blank.copy(), (200,200), 200, 255, thickness=-1) # creates a white circle on a black background. The circle is centered at (200,200) and has a radius of 200 pixels. The thickness of -1 means that the circle will be filled with the color 255 (white in grayscale).

cv.imshow('Rectangle', rectangle)
cv.imshow('Circle', circle)

# bitwise AND - intersecting
# This operation is useful for finding the intersection of two shapes in an image.
bitwise_and = cv.bitwise_and(rectangle, circle) # only shows the overlapping (intersection) area of the rectangle and circle

# bitwise OR - non-intersecting AND intersecting
bitwise_or = cv.bitwise_or(rectangle, circle) # all areas of rectangle n circle shows up
cv.imshow('Bitwise OR', bitwise_or)

# bitwise XOR - only non-intersecting
bitwise_xor = cv.bitwise_xor(rectangle, circle)
cv.imshow('Bitwise XOR', bitwise_xor)

# bitwiwse NOT - inverts the colors of the image.
bitwise_not = cv.bitwise_not(rectangle) # only takes in one parameter
cv.imshow('Bitwise NOT', bitwise_not)

cv.waitKey(0)