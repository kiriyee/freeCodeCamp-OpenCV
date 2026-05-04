import cv2 as cv
from rescale import rescaleFrame
import numpy as np

img = cv.imread('Photos/zara.webp')
resized_img = rescaleFrame(img, scale=0.2)

cv.imshow('Winter', resized_img)

blank = np.zeros(resized_img.shape, dtype='uint8')
cv.imshow('Blank', blank)

gray = cv.cvtColor(resized_img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

blur = cv.GaussianBlur(gray, (5,5), cv.BORDER_DEFAULT) # we added blur to reduce the noise in the image, which can help improve the accuracy of edge detection.
cv.imshow('Blur', blur)

canny = cv.Canny(blur, 125, 175)
cv.imshow('Canny', canny)


# THRESHOLDING - converts img to binary (b and w =  0 and 1)
# ret, thresh = cv.threshold(gray, 125, 255, cv.THRESH_BINARY) # this will convert the grayscale image to a binary image. the 125 is the threshold value. pixel values below 125 will be set to 0 (black), and pixel values above 125 will be set to 255 (white). the ret variable will contain the threshold value used, which is 125 in this case.
# cv.imshow('Thresholded', thresh)

# CONTOURS

"""this will find the contours in the canny image. 

the cv.RETR_LIST is the contour retrieval mode. it retrieves all of the contours without establishing any hierarchical relationships. 

RETR_EXTERNAL for the contours outside, RETR_TREE for the hierarchical relationships. 

the contours variable will be a list of all the contours found in the image. each contour is represented as a numpy array of points.
the hierarchies variable will be a numpy array that contains the hierarchy information for each contour.

CHAIN_APPROX_NONE will store all the points of the contour, while CHAIN_APPROX_SIMPLE will compress the contour and only store the endpoints of the line segments that make up the contour.
"""

contours, hierarchies = cv.findContours(canny, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE) 
print(f'Number of contours found: {len(contours)}')

cv.drawContours(blank, contours, -1, (0,0,255), thickness=1) 
# this will draw all the contours on the blank image. the -1 means that we want to draw all the contours. if you want to draw a specific contour, you can use the index of the contour in the contours list. for example, if you want to draw the first contour, you can use 0 instead of -1. the (0,255,0) is the color of the contour in BGR format (green in this case). thickness=1 means that the contour will be drawn with a thickness of 1 pixel.
cv.imshow('Contours Drawn', blank)

# it is recommended to use the canny image for finding contours because it provides a clearer and more defined representation of the edges in the image, which can lead to more accurate contour detection, over the thresholded image, which may contain more noise and less defined edges, making it harder to accurately detect contours.

cv.waitKey(0)