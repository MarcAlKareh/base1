import cv2
import numpy as np

cap = cv2.videocapture(0)

while True:
    ret, frame, = cap.read()

    cv2.imshow('frame', frame)

    if cv2.waitkey(1) == ord('x'):
        break

cap.release()
cv2.destroyAllWindows()


