import cv2
import numpy as np
import time
from djitellopy import Tello
from simple_pid import PID

pid = PID(Kp=0.5, Kd=0.1, Ki=0.05, setpoint=1)
modelFile = "res10_300x300_ssd_iter_140000.caffemodel"
configFile = "deploy.prototxt"

net = cv2.dnn.readNetFromCaffe(configFile, modelFile)

w, h = 360, 240
# me = Tello()
# me.connect()

# time.sleep(5)
# me.streamon()
# time.sleep(2)
# me.takeoff()

# me.send_rc_control(0, 0, 25, 0)
# time.sleep(3)

# fbRange = [6200, 6800]
# #pid = [0.4, 0.4, 0]
# error = 0



def findFace(img):
    h, w = img.shape[:2]

    
    small = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)
    h, w = small.shape[:2]
    blob = cv2.dnn.blobFromImage(small, 1.0, (300, 300),
                                (104, 117, 123), swapRB=False, crop=False)

    
    # Create blob from image (required for DNN)
    blob = cv2.dnn.blobFromImage(img, 1.0, (300, 300),
                                 (104, 117, 123), swapRB=False, crop=False)

    net.setInput(blob)
    detections = net.forward()

    faceCenters = []
    faceAreas = []

    for i in range(detections.shape[2]):
        confidence = detections[0, 0, i, 2]

        if confidence > 0.5:  # Confidence threshold
            box = detections[0, 0, i, 3:7] * [w, h, w, h]
            (x1, y1, x2, y2) = box.astype("int")

            # Keep box inside frame
            x1, y1 = max(0, x1), max(0, y1)
            x2, y2 = min(w, x2), min(h, y2)

            width = x2 - x1
            height = y2 - y1
            area = width * height

            centerX = x1 + width // 2
            centerY = y1 + height // 2

            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 0, 255), 2)
            cv2.circle(img, (centerX, centerY), 5, (0, 255, 0), cv2.FILLED)

            faceCenters.append((centerX, centerY))
            faceAreas.append(area)

    if faceAreas:
        i = faceAreas.index(max(faceAreas))
        return img, (faceCenters[i], faceAreas[i])
    else:
        return img, ((0, 0), 0)

    
def trackFace(info, w, pid, pError):
    area = info[1]
    x,y = info[0]
    error = x - (w // 2)
    yaw = pid(error)
    yaw = int(np.clip(yaw, -100, 100))
    fb = 0
    
    if area > fbRange[0] and area < fbRange[1]:
        fb = 9
    elif area > fbRange[1]:
        fb = -20
    elif area < fbRange[1] and area != 0:
        fb = 14
    
    if x == 0:
        yaw = 0
        error = 0
    
    print(fb, yaw)

    me.send_rc_control(0, fb, 0, yaw)
    return error

        
cap = cv2.VideoCapture(0)
while True:
    _, img = cap.read()
    #img = me.get_frame_read().frame
    #cv2.resize(img, (w,h))
    img, info = findFace(img)
    #error = trackFace(me=me, info=info, w=w, pid=pid, pError=error)
    cv2.imshow("Output", img)
    time.sleep(0.1)
    if cv2.waitKey(1) and 0xFF == ord("q"):
        #me.land()
        break