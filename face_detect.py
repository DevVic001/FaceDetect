import cv2
import face_recognition as face_recog
import numpy as np
import os

cap1 = cv2.imread(os.path.join('known_faces', 'group.png')) #first of all read the first image
cap2 = cv2.VideoCapture(0)

#now convert the image from BGR TO RGB that face_recognition library uses
rgb_cap1 = cv2.cvtColor(cap1, cv2.COLOR_BGR2RGB)

#now  detect face region in the image and apply blur to that region
face_locations1 = face_recog.face_locations(rgb_cap1, model='cnn') #it will return the location of the face in the image  
#find all face landmarks in the image
face_landmarks_lists1 = face_recog.face_landmarks(rgb_cap1) 

# Draw points for first image 
for face_landmark1 in face_landmarks_lists1:
    #loop through each facial feature (like eyes, nose, mouth etc)
    for facial_feature in face_landmark1.keys():
        #get the points of the facial feature
        points = np.array(face_landmark1[facial_feature])
        #draw a convex hull around the facial feature
        for (x,y) in points:
             #draw a green circle at each point of the facial feature
            cv2.circle(cap1, (x,y), 1, (0,255,0), -2)  # (image, center, radius, color, thickness)   


# read frame form webcam (second image)
while True:
    ret, frame = cap2.read()
    if not ret:
        break
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) #convert to RGB that face_recognition library uses
    face_locations2 = face_recog.face_locations(rgb_frame, model='cnn') #detect face locations
    face_landmarks_lists2 = face_recog.face_landmarks(rgb_frame) #find all face landmarks in the image
    # Draw points for second image
    for face_landmark2 in face_landmarks_lists2:
        #loop through each facial feature (like eyes, nose, mouth etc)
        for facial_feature in face_landmark2.keys():
            #get the points of the facial feature
            points = np.array(face_landmark2[facial_feature])
            #draw a convex hull around the facial feature
            for (x,y) in points:
                 #draw a green circle at each point of the facial feature
                cv2.circle(frame, (x,y), 1, (0,255,0), -2)  # (image, center, radius, color, thickness)

    cv2.imshow('Webcam Face Landmarks', frame)
    cv2.imshow('Face 1 Landmarks', cap1) 
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

 

cap2.release()
cv2.destroyAllWindows()





