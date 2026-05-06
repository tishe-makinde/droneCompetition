import time, cv2
from threading import Thread
from djitellopy import Tello

tello = Tello()

tello.connect()
time.sleep(2)
tello.send_command_without_return("command")

# keepRecording = True
# tello.streamon()
# time.sleep(7)
# frame_read = tello.get_frame_read()

# while True:
#     img = tello.get_frame_read().frame
#     img = cv2.resize(img, (360,240))
#     cv2.imshow("results", img)
#     cv2.waitKey(1)

# def videoRecorder():

#     height, width, _ = frame_read.frame.shape
#     video = cv2.VideoWriter('video.avi', cv2.VideoWriter_fourcc(*'XVID'), 30, (width, height))

#     while keepRecording:
#         video.write(frame_read.frame)
#         time.sleep(1 / 30)

#     video.release()

# # we need to run the recorder in a seperate thread, otherwise blocking options
# #  would prevent frames from getting added to the video

# recorder = Thread(target=videoRecorder)
# recorder.start()

tello.takeoff()
tello.counter
time.sleep(7)
tello.send_command_with_return("ccw 360")
time.sleep(7)
# tello.rotate_counter_clockwise(360)
tello.land()

# keepRecording = False
# recorder.join()