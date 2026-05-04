import cv2 as cv
import numpy as np

img = cv.imread('Photos/dirtywork.jpg')
cv.imshow('Dirty Work', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# Simple Thresholding
"""100 is the threshold value, 255 is the max value, 
THRESH_BINARY is the type of thresholding. 
It returns the threshold value (threshold) and the thresholded image (thresh). 
the lower the threshold value (2nd parameter), the whiter the image"""

threshold, thresh = cv.threshold(gray, 100, 255, cv.THRESH_BINARY) 
cv.imshow('Simple Thresholded', thresh)

# Inverse Thresholding
threshold, thresh_inv = cv.threshold(gray, 100, 255, cv.THRESH_BINARY_INV) 
cv.imshow('Simple Thresholded Inverse', thresh_inv)

# Adaptive Thresholding - it calculates the threshold for a small region of the image, which allows for different threshold values in different areas of the same image. Simple makes u set the value urself
"""255 is the max value, 
ADAPTIVE_THRESH_MEAN_C is the adaptive method, 
11 is the block size (size of the neighborhood area), 
and 3 is the constant subtracted from the mean."""

adaptive_thresh = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, 11, 9) 
cv.imshow('Adaptive Thresholding', adaptive_thresh)

cv.waitKey(0)