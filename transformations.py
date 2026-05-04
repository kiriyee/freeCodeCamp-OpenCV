import cv2 as cv
import numpy as np
from rescale import rescaleFrame

img = cv.imread('Photos/Winter.jpg')
resized_img = rescaleFrame(img, scale=0.2) # imported and called a function from rescale.py cuz anlaki ng pic

cv.imshow('Winter', resized_img)

# Translation
def translate(resized_img, x, y):
    transMat = np.float32([[1,0,x], [0,1,y]]) # this is the translation matrix. positive x values will move the image to the right, while positive y values will move the image down, and so on. for the x axis, [1,0,x] means that the x values will be multiplied by 1 (no change), the y values will be multiplied by 0 (no change), and the x values will be added by x (the translation value). for the y axis, [0,1,y] means that the x values will be multiplied by 0 (no change), the y values will be multiplied by 1 (no change), and the y values will be added by y (the translation value).
    dimensions = (resized_img.shape[1], resized_img.shape[0]) # this is the size of the output image. it should be the same as the input image. 1 is width, 0 is height.
    return cv.warpAffine(resized_img, transMat, dimensions)

translated = translate(resized_img, 100, 100)
cv.imshow('Translated', translated)

# Rotation
def rotate(img, angle, rotPoint=None):
    (height,width) = resized_img.shape[:2] # this is the height and width of the image. we only need the first two values because the third value is the number of channels (BGR).

    if rotPoint is None:
        rotPoint = (width//2, height//2) # this is the center of the image. we use integer division to get the center point.

    rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0) # this is the rotation matrix. the 1.0 is the scale factor. if you want to shrink the image, you can use a value less than 1.0, and if you want to enlarge the image, you can use a value greater than 1.0.
    dimensions = (width, height)

    return cv.warpAffine(resized_img, rotMat, dimensions)

rotated = rotate(resized_img, 45) # gotta create the rotate function first before calling it. the 45 is the angle of rotation in degrees. positive values will rotate the image counter-clockwise, while negative values will rotate the image clockwise.
cv.imshow('Rotated', rotated)

rotated_notCenter = rotate(resized_img, 45, rotPoint=(100,100)) # this will rotate the image around the point (100,100) instead of the center.
cv.imshow('Rotated Not Center', rotated_notCenter)

# Resizing
resized = cv.resize(resized_img, (500,500), interpolation=cv.INTER_AREA)
cv.imshow('Resized', resized)

# Flipping
flip = cv.flip(resized_img, 0) # 0 = vertical flip, 1 = horizontal flip, -1 = both vertical and horizontal flip.
cv.imshow('Flip', flip)

cv.waitKey(0)