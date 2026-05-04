import cv2 as cv
import matplotlib.pyplot as plt
from rescale import rescaleFrame

img = cv.imread('Photos/winter.jpg')
resized_img = rescaleFrame(img, scale=0.2)

# plt.imshow(img) # OpenCV uses BGR color format by default, while Matplotlib uses RGB color format. So when you display an image using Matplotlib, the colors may appear incorrect (e.g., blue and red channels swapped)
# plt.show()

# BGR to Grayscale
gray = cv.cvtColor(resized_img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# BGR to HSV
hsv = cv.cvtColor(resized_img, cv.COLOR_BGR2HSV)
cv.imshow('HSV', hsv)

# BGR to L*a*b
lab = cv.cvtColor(resized_img, cv.COLOR_BGR2LAB)
cv.imshow('L*a*b', lab) # the L*a*b color space has three channels: L* for lightness, a* for the green-red component, and b* for the blue-yellow component. it is designed to approximate human vision and is often used in image processing tasks that require color manipulation or analysis.

# BRG to RGB
rgb = cv.cvtColor(resized_img, cv.COLOR_BGR2RGB)
cv.imshow('RGB', rgb)

# HSV to BGR
hsv_bgr = cv.cvtColor(hsv, cv.COLOR_HSV2BGR)
cv.imshow('HSV to BGR', hsv_bgr)

plt.imshow(rgb) # this will display the image in the correct color format (RGB) using Matplotlib.
plt.show()

cv.waitKey(0)