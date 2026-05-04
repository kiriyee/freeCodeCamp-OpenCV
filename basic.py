import cv2 as cv
from rescale import rescaleFrame

img = cv.imread('Photos/winter.jpg')
resized_img = rescaleFrame(img, scale=0.2) # imported and called a function from rescale.py cuz anlaki ng pic

cv.namedWindow('Winter') # pre-creates the Winter window so the move window can actually move something. if u dont do this, the move window will not work because the window has not been created yet.
cv.moveWindow('Winter', 100, 100) # moves the window to (100,100) on the screen. 
cv.imshow('Winter', resized_img)

# Converting to Grayscale
gray = cv.cvtColor(resized_img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# Blur
blur = cv.GaussianBlur(resized_img, (3,3), cv.BORDER_DEFAULT) # the (3,3) is the kernel size. must be an odd number
cv.imshow('Blur', blur)

# Edge Cascade
"""for displaying edges. u can do img or, in this case, blur. so that the edges detected r from the blurred img. 
the 125 and 175 are the lower and upper thresholds for the hysteresis procedure in the Canny edge detection algorithm. 
edges with intensity gradient above the upper threshold (175) are considered strong edges, while those below the lower threshold (125) are considered weak edges. 
edges with intensity gradient between the two thresholds are considered weak edges and will only be included in the output if they are connected to strong edges."""

canny = cv.Canny(blur, 125, 175) 
cv.imshow('Canny Edges', canny)

# Dilating the Image
dilated = cv.dilate(canny, (7,7), iterations=3) # iteration=1 means that the dilation will be applied once. you can increase the number of iterations to make the edges thicker.
cv.imshow('Dilated', dilated)

# Eroding
eroded = cv.erode(dilated, (7,7), iterations=3) # the erosion will be applied to the dilated image. this will make the edges thinner again.
cv.imshow('Eroded', eroded)

# Resize
"""you can also use a scale factor instead of a fixed (500,500). 
interpolation=cv.INTER_AREA is used for shrinking the image. if u want to enlarge the image, you can use cv.INTER_LINEAR or cv.INTER_CUBIC."""

resized = cv.resize(img, (500,500), interpolation=cv.INTER_AREA) 
cv.imshow('Resized', resized)

# Cropping
cropped = resized_img[50:200, 200:400] # this will crop the image from row 50 to 200 and column 200 to 400.
cv.imshow('Cropped', cropped)

cv.waitKey(0)