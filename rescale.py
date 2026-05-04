import cv2 as cv

# RESCALING FRAMES (IMAGES, VIDEOS, LIVE FEED)
def rescaleFrame(frame, scale=0.75): #0.75 is default
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

# FOR LIVE VIDEO FEED ONLY
def changeRes(width, height):
    capture.set(3, width)
    capture.set(4, height)

# -----------------------------------------------------------------

if __name__ == "__main__": # this block of code will only run if this script is executed directly, and not if it's imported as a module in another script. This is useful for testing or running the code in this script without affecting other scripts that might import it.
    img = cv.imread('Photos/winter.jpg')
    resized_image = rescaleFrame(img, scale=0.2)
    cv.imshow('Original Image', img) 
    cv.imshow('Resized Image', resized_image)

    # ----------------------------------------------------------------

    capture = cv.VideoCapture('Videos/1.mp4')

    while True:
        isTrue, frame = capture.read()
        cv.imshow('Video', frame)

        frame_resized = rescaleFrame(frame, scale=0.2) # you can change the scale factor as needed. if u dont put scale, it will use the default value of 0.75
        cv.imshow('Video Resized', frame_resized)

        if cv.waitKey(20) & 0xFF == ord('d'):
            break

    capture.release() 
    cv.destroyAllWindows() 