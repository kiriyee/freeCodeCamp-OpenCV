import os
import cv2 as cv
import numpy as np

# you can either make a list of the people you want to train the model on, 
people = ['Winter', 'Jaemin', 'Joy', 'Dokyeom', 'Manon']

#or you can use os.listdir to get the names of the folders in the directory where you have stored the images of the people you want to train the model on.
# p = []
# for i in os.listdir(r'C:\Users\user\Downloads\Learnin OpenCV\Faces'):
#     p.append(i)

# print(p)

DIR = r'C:\Users\user\Downloads\Learnin OpenCV\Faces\Training' # this is the directory where you have stored the images of the people you want to train the model on.

haar_cascade = cv.CascadeClassifier('haar_face.xml')
features = []
labels = []

def create_train():
    for person in people:
        path = os.path.join(DIR, person)
        label = people.index(person) # this will assign a label to each person based on their index in the people list. for example, if Winter is the first person in the list, they will be assigned a label of 0

        for img in os.listdir(path):
            img_path = os.path.join(path,img)

            img_array = cv.imread(img_path) # this will read the image and store it in the img_array variable.
            gray = cv.cvtColor(img_array, cv.COLOR_BGR2GRAY) 

            faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6) # this will detect the faces in the grayscale image and return the coordinates of the rectangles that contain the faces to the faces_rect variable.

            for (x,y,w,h) in faces_rect:
                faces_roi = gray[y:y+h, x:x+w] # this will extract the region of interest (the face) from the grayscale image using the coordinates of the rectangle that contains the face.
                features.append(faces_roi) # this will append the extracted face to the features list.
                labels.append(label) # this will append the label of the person to the labels list.
            
create_train()
print('Training done -----------------------')

features = np.array(features, dtype='object') # this will convert the features list to a numpy array. we need to specify the dtype as 'object' because the features list contains images, which are arrays of different sizes.
labels = np.array(labels)

face_recognizer = cv.face.LBPHFaceRecognizer_create() # this will create a face recognizer using the Local Binary Patterns Histograms (LBPH) algorithm.

# Train the Recognizer on the features list and labels list.
face_recognizer.train(features, labels)

face_recognizer.save('face_trained.yml') # this will save the trained model to a file named 'face_trained.yml'. you can use this file to load the trained model later and use it for face recognition.
np.save('features.npy', features) # this will save the features array to a file named 'features.npy'.
np.save('labels.npy', labels) # this will save the labels array to a file named 'labels.npy'.