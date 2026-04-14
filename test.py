import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector
from keras.models import load_model

model = load_model('cnn8grps_rad1_model.h5')
hd = HandDetector(maxHands=1)
hd2 = HandDetector(maxHands=1)

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    frame = cv2.flip(frame, 1)
    hands, image = hd.findHands(frame, draw=True, flipType=True)

    if hands:
        hand = hands[0]
        x, y, w, h = hand["bbox"]
        offset = 29

        y1 = max(0, y - offset)
        y2 = min(frame.shape[0], y + h + offset)
        x1 = max(0, x - offset)
        x2 = min(frame.shape[1], x + w + offset)
        cropped = frame[y1:y2, x1:x2]

        if cropped.size > 0:
            white = np.ones((400, 400, 3), np.uint8) * 255
            resized = cv2.resize(cropped, (400, 400))

            handz, _ = hd2.findHands(resized, draw=False, flipType=True)
            if handz:
                pts = handz[0]['lmList']
                processed = resized.reshape(1, 400, 400, 3)
                prob = np.array(model.predict(processed, verbose=0)[0], dtype='float32')
                ch1 = np.argmax(prob)
                print(f"Predicted class group: {ch1}, probabilities: {np.round(prob, 2)}")

                cv2.putText(frame, f"Class: {ch1}", (30, 60),
                           cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 2)

    cv2.imshow("Test Prediction", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()