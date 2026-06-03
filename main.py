import cv2
import numpy as np
import face_recognition
import os
from datetime import datetime

# Path to images
path = 'ImagesAttendance'
images = []
classNames = []

# Load images safely
myList = os.listdir(path)
print("Loaded Images:", myList)

for cl in myList:
    img_path = os.path.join(path, cl)
    curImg = cv2.imread(img_path)

    if curImg is None:
        print(f"⚠ Skipping invalid image: {cl}")
        continue

    images.append(curImg)
    classNames.append(os.path.splitext(cl)[0])

print("Class Names:", classNames)


# Encode faces
def findEncodings(images):
    encodeList = []

    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encodes = face_recognition.face_encodings(img)

        if len(encodes) > 0:
            encodeList.append(encodes[0])
        else:
            print("⚠ No face found in one image, skipping...")

    return encodeList


# ✅ FIXED ATTENDANCE FUNCTION
def markAttendance(name):
    filename = 'Attendance.csv'

    # Create file with header if not exists
    if not os.path.exists(filename):
        with open(filename, 'w') as f:
            f.write("Name,Time,Date\n")

    with open(filename, 'r+') as f:
        lines = f.readlines()

        now = datetime.now()
        dateString = now.strftime('%Y-%m-%d')
        timeString = now.strftime('%H:%M:%S')

        already_marked = False

        for line in lines:
            entry = line.strip().split(',')

            if len(entry) >= 3:
                # ✅ Check same name AND same date
                if entry[0] == name and entry[2] == dateString:
                    already_marked = True
                    break

        if not already_marked:
            f.write(f"{name},{timeString},{dateString}\n")
            print(f"✅ Attendance Marked for {name}")
        else:
            print(f"⏩ Already marked today: {name}")


encodeListKnown = findEncodings(images)
print("✅ Encoding Complete")


# Camera detection
cap = None

for backend in [cv2.CAP_MSMF, cv2.CAP_DSHOW]:
    for i in range(3):
        temp = cv2.VideoCapture(i, backend)
        if temp.isOpened():
            print(f"✅ Using camera {i} with backend {backend}")
            cap = temp
            break
    if cap:
        break

if cap is None:
    print("❌ Cannot access camera")
    exit()


# Webcam loop
while True:
    success, img = cap.read()

    if not success or img is None:
        print("⚠ Frame not captured")
        continue

    imgS = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)

    facesCurFrame = face_recognition.face_locations(imgS)
    encodesCurFrame = face_recognition.face_encodings(imgS, facesCurFrame)

    for encodeFace, faceLoc in zip(encodesCurFrame, facesCurFrame):

        if len(encodeListKnown) == 0:
            continue

        matches = face_recognition.compare_faces(encodeListKnown, encodeFace)
        faceDis = face_recognition.face_distance(encodeListKnown, encodeFace)

        matchIndex = np.argmin(faceDis)

        if matches[matchIndex]:
            name = classNames[matchIndex].upper()

            print("Detected:", name)  # 🔥 Debug line

            y1, x2, y2, x1 = faceLoc
            y1, x2, y2, x1 = y1*4, x2*4, y2*4, x1*4

            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.rectangle(img, (x1, y2-35), (x2, y2), (0, 255, 0), cv2.FILLED)

            cv2.putText(img, name, (x1+6, y2-6),
                        cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)

            markAttendance(name)

    cv2.imshow('Webcam', img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()