import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector
from keras.models import load_model
import traceback

try:
    model = load_model('cnn8grps_rad1_model.h5')
    hd = HandDetector(maxHands=1)
    hd2 = HandDetector(maxHands=1)

    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("ERROR: Camera not opened!")
    else:
        print("Camera opened successfully")

    while True:
        success, frame = cap.read()
        if not success:
            print("ERROR: Could not read frame")
            break

        cv2.imshow("Test", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except Exception as e:
    print("ERROR:", e)
    traceback.print_exc()
    input("Press Enter to close...")  # keeps window open

cap.release()
cv2.destroyAllWindows()