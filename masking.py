import cv2 as cv
import numpy as np

img = cv.imread('Photos/dirtywork.jpg')
cv.imshow('Dirty Work', img)

blank = np.zeros(img.shape[:2], dtype='uint8') # VERY important to use [:2] (makes the blank window the same size of the img). otherwise, it wont work
cv.imshow('Blank', blank)

circle = cv.circle(blank.copy(), (img.shape[1]//2 + 45, img.shape[0]//2), 100, 255, thickness=-1) # The circle is centered at the center of the image, but 45 pixels to the right (img.shape[1]//2 + 45, img.shape[0]//2) and has a radius of 100 pixels. The thickness of -1 means that the circle will be filled with the color 255 (white in grayscale).
# cv.imshow('Mask', mask)

rectangle = cv.rectangle(blank.copy(), (30,30), (370,370), 255, -1)

# u can combine shapes to create a mask of any shape u want. 
weird_shape = cv.bitwise_or(circle, rectangle)
cv.imshow('Weird Shape', weird_shape)

masked = cv.bitwise_and(img,img,mask=weird_shape) # applies the mask to the original image using a bitwise AND operation. This will keep only the parts of the original image that correspond to the white areas of the mask (the circular area in this case) and set the rest to black.
cv.imshow('Weird Shaped Masked Image', masked)

cv.waitKey(0)