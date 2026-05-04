import cv2 as cv

img = cv.imread('Photos/dirtywork.jpg')
cv.imshow('Dirty Work', img)

# Averaging - The average blur works by taking the average of all the pixels in the kernel area and replacing the central pixel with that average value. This results in a blur effect
average = cv.blur(img, (3,3))
cv.imshow('Average Blur', average)

# Gaussian Blur - The Gaussian kernel gives more weight to the central pixels and less weight to the surrounding pixels, which results in a smoother blur compared to averaging.
gauss = cv.GaussianBlur(img, (3,3), 0) # The 0 is the standard deviation in the X and Y directions. If it is set to 0, it will be calculated based on the kernel size.
cv.imshow('Gaussian Blur', gauss)

# Median Blur - The median blur works by taking the median of all the pixels in the kernel area and replacing the central pixel with that median value. This is particularly effective for removing salt-and-pepper noise from an image.
median = cv.medianBlur(img, 3)
cv.imshow('Median Blur', median)

# Bilateral Blur - The bilateral filter is a non-linear, edge-preserving, and noise-reducing smoothing filter. It works by considering both the spatial proximity and the intensity difference of pixels when calculating the blur. This allows it to blur the image while preserving edges.
bilateral = cv.bilateralFilter(img, 5, 75, 75) 
cv.imshow('Bilateral Blur', bilateral)
"""The first parameter is the diameter of the pixel neighborhood, 
the second parameter is the sigma in the color space. the larger the value, the more colors in the neighborhood will be considered when blurring,
and the third parameter is the sigma in the coordinate space. The larger the value, the more distant pixels will influence each other when blurring."""


cv.waitKey(0)