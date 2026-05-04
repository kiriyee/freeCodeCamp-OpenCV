import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img = cv.imread('Photos/dirtywork.jpg')
cv.imshow('Dirty Work', img)

blank = np.zeros(img.shape[:2], dtype='uint8')

# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# cv.imshow('Gray', gray)

mask = cv.circle(blank, (img.shape[1]//2, img.shape[0]//2), 100, 255, thickness=-1) # creates a circular mask centered at the center of the image with a radius of 100 pixels. The mask will be white (255) in the circular area and black (0) elsewhere.

masked = cv.bitwise_and(img, img, mask=mask) # img is the source image, img is the destination image (the result will be stored in this variable), and mask is the mask that we want to apply to the image. The bitwise AND operation will keep only the parts of the original image that correspond to the white areas of the mask (the circular area in this case) and set the rest to black.
cv.imshow('Mask', masked)

# GRAY HISTOGRAM
""" shows the distribution of pixel intensities in the grayscale image. 
the x-axis represents the pixel intensity values (0-255), 
and the y-axis represents the number of pixels that have each intensity value."""

# gray_hist = cv.calcHist([gray], [0], None, [256], [0,256]) 

"""the first parameter is the source image (in this case, the grayscale image), 
the second parameter is the index of the channel for which we want to compute the histogram (0 for grayscale), 
the third parameter is a mask (we can use None to compute the histogram for the entire image), 
the fourth parameter is the number of bins (256 for pixel intensity values from 0 to 255), 
and the fifth parameter is the range of pixel intensity values (0 to 256).
"""

# plt.figure()
# plt.title('Grayscale Histogram')
# plt.xlabel('Bins')
# plt.ylabel('# of Pixels')
# plt.plot(gray_hist)
# plt.xlim([0, 256]) # limits the x-axis to the range of pixel intensity values (0-255)
# plt.show()

# Histogram with Masking
# gray_hist = cv.calcHist([gray], [0], mask, [256], [0,256]) 

# plt.figure()
# plt.title('Grayscale Histogram with Masking')
# plt.xlabel('Bins')
# plt.ylabel('# of Pixels')
# plt.plot(gray_hist)
# plt.xlim([0, 256])
# plt.show()

# -----------------------------------------------------------------

# COLOR HISTOGRAM
plt.figure()
plt.title('Color Histogram')
plt.xlabel('Bins')
plt.ylabel('# of Pixels')
colors = ('b', 'g', 'r') # we can also compute histograms for each color channel in a color image. We can use a loop to compute and plot the histogram for each channel separately.
for i,col in enumerate(colors):
    hist = cv.calcHist([img], [i], mask, [256], [0,256]) 
    plt.plot(hist, color=col)
    plt.xlim([0,256])

plt.show()
"""for individual color channels, 
we can specify the channel index in the second parameter of the cv.calcHist function. 
blue = [0], green = [1], red = [2], all = [i]
We can also specify a mask to compute the histogram for a specific region of interest in the image. in the 3rd parameter of the cv.calcHist function."""

cv.waitKey(0)