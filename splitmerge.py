import cv2 as cv
import numpy as np

img = cv.imread('Photos/dirtywork.jpg')
cv.imshow('Dirty Work', img)

blank = np.zeros(img.shape[:2], dtype='uint8')

# Split the image into its color channels: red, green, blue
b,g,r = cv.split(img)

blue = cv.merge([b, blank, blank])
green = cv.merge([blank, g, blank]) 
red = cv.merge([blank,blank,r])

cv.imshow('Blue', blue)
cv.imshow('Green', green)
cv.imshow('Red', red)

print(img.shape) # height, width, number of channels
print(b.shape)
print(g.shape)
print(r.shape)

merged = cv.merge([b,g,r])
cv.imshow('Merged Image', merged)

cv.waitKey(0)