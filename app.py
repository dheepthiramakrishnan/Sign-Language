# from flask import Flask, Response, render_template, jsonify
# import cv2
# import math
# import numpy as np
# from cvzone.HandTrackingModule import HandDetector
# from keras.models import load_model
# import traceback
# import os

# app = Flask(__name__)

# # Initialize global variables and models
# model = load_model('cnn8grps_rad1_model.h5')
# white = np.ones((400, 400), np.uint8) * 255
# cv2.imwrite("white.jpg", white)

# # Initialize hand detectors
# hd = HandDetector(maxHands=1)
# hd2 = HandDetector(maxHands=1)

# # Global variable to store latest prediction
# latest_prediction = None

# # Define finger connections globally
# finger_connections = [
#     (0, 1, 2, 3, 4),    # Thumb
#     (0, 5, 6, 7, 8),    # Index
#     (0, 9, 10, 11, 12), # Middle
#     (0, 13, 14, 15, 16),# Ring
#     (0, 17, 18, 19, 20) # Pinky
# ]

# # Define colors globally
# colors = [
#     (255, 0, 0),    # Blue for thumb
#     (0, 255, 0),    # Green for index
#     (0, 255, 255),  # Yellow for middle
#     (255, 0, 255),  # Magenta for ring
#     (128, 0, 255)   # Purple for pinky
# ]

# def distance(x, y):
#     return math.sqrt(((x[0] - y[0]) ** 2) + ((x[1] - y[1]) ** 2))

# def distance_3d(x, y):
#     return math.sqrt(((x[0] - y[0]) ** 2) + ((x[1] - y[1]) ** 2) + ((x[2] - y[2]) ** 2))

# def classify_gesture(ch1, ch2, pts):
#     # Port all the classification logic from original code
#     if ch1 == 0:
#         ch1 = 'S'
#         if pts[4][0] < pts[6][0] and pts[4][0] < pts[10][0] and pts[4][0] < pts[14][0] and pts[4][0] < pts[18][0]:
#             ch1 = 'A'
#         if pts[4][0] > pts[6][0] and pts[4][0] < pts[10][0] and pts[4][0] < pts[14][0] and pts[4][0] < pts[18][0] and pts[4][1] < pts[14][1] and pts[4][1] < pts[18][1]:
#             ch1 = 'T'
#         if pts[4][1] > pts[8][1] and pts[4][1] > pts[12][1] and pts[4][1] > pts[16][1] and pts[4][1] > pts[20][1]:
#             ch1 = 'E'
#         if pts[4][0] > pts[6][0] and pts[4][0] > pts[10][0] and pts[4][0] > pts[14][0] and pts[4][1] < pts[18][1]:
#             ch1 = 'M'
#         if pts[4][0] > pts[6][0] and pts[4][0] > pts[10][0] and pts[4][1] < pts[18][1] and pts[4][1] < pts[14][1]:
#             ch1 = 'N'

#     if ch1 == 2:
#         if distance(pts[12], pts[4]) > 42:
#             ch1 = 'C'
#         else:
#             ch1 = 'O'

#     if ch1 == 3:
#         if (distance(pts[8], pts[12])) > 72:
#             ch1 = 'G'
#         else:
#             ch1 = 'H'

#     if ch1 == 7:
#         if distance(pts[8], pts[4]) > 42:
#             ch1 = 'Y'
#         else:
#             ch1 = 'J'

#     if ch1 == 4:
#         ch1 = 'L'

#     if ch1 == 6:
#         ch1 = 'X'

#     if ch1 == 5:
#         if pts[4][0] > pts[12][0] and pts[4][0] > pts[16][0] and pts[4][0] > pts[20][0]:
#             if pts[8][1] < pts[5][1]:
#                 ch1 = 'Z'
#             else:
#                 ch1 = 'Q'
#         else:
#             ch1 = 'P'

#     if ch1 == 1:
#         if (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] > pts[16][1] and pts[18][1] > pts[20][1]):
#             ch1 = 'B'
#         if (pts[6][1] > pts[8][1] and pts[10][1] < pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]):
#             ch1 = 'D'
#         if (pts[6][1] < pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] > pts[16][1] and pts[18][1] > pts[20][1]):
#             ch1 = 'F'
#         if (pts[6][1] < pts[8][1] and pts[10][1] < pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] > pts[20][1]):
#             ch1 = 'I'
#         if (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] > pts[16][1] and pts[18][1] < pts[20][1]):
#             ch1 = 'W'
#         if (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]) and pts[4][1] < pts[9][1]:
#             ch1 = 'K'
#         if ((distance(pts[8], pts[12]) - distance(pts[6], pts[10])) < 8) and (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]):
#             ch1 = 'U'
#         if ((distance(pts[8], pts[12]) - distance(pts[6], pts[10])) >= 8) and (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]) and (pts[4][1] > pts[9][1]):
#             ch1 = 'V'
#         if (pts[8][0] > pts[12][0]) and (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]):
#             ch1 = 'R'

#     # Special characters
#     if ch1 in ['1', 'E', 'S', 'X', 'Y', 'B']:
#         if (pts[6][1] > pts[8][1] and pts[10][1] < pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] > pts[20][1]):
#             ch1 = 'Space'

#     if ch1 in ['E', 'Y', 'B']:
#         if (pts[4][0] < pts[5][0]):
#             ch1 = 'Next'

#     if ch1 in ['Next', 'B', 'C', 'H', 'F']:
#         if (pts[0][0] > pts[8][0] and pts[0][0] > pts[12][0] and pts[0][0] > pts[16][0] and pts[0][0] > pts[20][0]) and pts[4][1] < pts[8][1] and pts[4][1] < pts[12][1] and pts[4][1] < pts[16][1] and pts[4][1] < pts[20][1]:
#             ch1 = 'Backspace'

#     return ch1

# def process_frame(frame):
#     global latest_prediction
#     try:
#         frame = cv2.flip(frame, 1)
#         hands, image = hd.findHands(frame, draw=False, flipType=True)
#         predicted_char = None

#         if hands and len(hands) > 0:
#             hand = hands[0]
#             bbox = hand["bbox"]
#             x, y, w, h = bbox
            
#             offset = 29
#             image = frame[y - offset:y + h + offset, x - offset:x + w + offset]
#             white = cv2.imread("white.jpg")
            
#             handz, image2 = hd2.findHands(image, draw=False, flipType=True)
            
#             if handz and len(handz) > 0:
#                 hand = handz[0]
#                 pts = hand['lmList']
                
#                 # Draw hand skeleton
#                 os = ((400 - w) // 2) - 15
#                 os1 = ((400 - h) // 2) - 15
                
#                 # Drawing lines for hand skeleton
#                 for t in range(0, 4, 1):
#                     cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
#                             (pts[t + 1][0] + os, pts[t + 1][1] + os1),
#                             (0, 255, 0), 3)
#                 for t in range(5, 8, 1):
#                     cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
#                             (pts[t + 1][0] + os, pts[t + 1][1] + os1),
#                             (0, 255, 0), 3)
#                 for t in range(9, 12, 1):
#                     cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
#                             (pts[t + 1][0] + os, pts[t + 1][1] + os1),
#                             (0, 255, 0), 3)
#                 for t in range(13, 16, 1):
#                     cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
#                             (pts[t + 1][0] + os, pts[t + 1][1] + os1),
#                             (0, 255, 0), 3)
#                 for t in range(17, 20, 1):
#                     cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
#                             (pts[t + 1][0] + os, pts[t + 1][1] + os1),
#                             (0, 255, 0), 3)

#                 # Additional hand skeleton connections
#                 cv2.line(white, (pts[5][0] + os, pts[5][1] + os1),
#                         (pts[9][0] + os, pts[9][1] + os1), (0, 255, 0), 3)
#                 cv2.line(white, (pts[9][0] + os, pts[9][1] + os1),
#                         (pts[13][0] + os, pts[13][1] + os1), (0, 255, 0), 3)
#                 cv2.line(white, (pts[13][0] + os, pts[13][1] + os1),
#                         (pts[17][0] + os, pts[17][1] + os1), (0, 255, 0), 3)
#                 cv2.line(white, (pts[0][0] + os, pts[0][1] + os1),
#                         (pts[5][0] + os, pts[5][1] + os1), (0, 255, 0), 3)
#                 cv2.line(white, (pts[0][0] + os, pts[0][1] + os1),
#                         (pts[17][0] + os, pts[17][1] + os1), (0, 255, 0), 3)

#                 # Draw points
#                 for i in range(21):
#                     cv2.circle(white, (pts[i][0] + os, pts[i][1] + os1), 2, (0, 0, 255), 1)

#                 # Draw fingers with different colors
#                 lmList = hand["lmList"]
#                 for finger, color in zip(finger_connections, colors):
#                     for i in range(len(finger) - 1):
#                         start_point = (lmList[finger[i]][0], lmList[finger[i]][1])
#                         end_point = (lmList[finger[i + 1]][0], lmList[finger[i + 1]][1])
#                         cv2.line(frame, start_point, end_point, color, 2)

#                 # Prediction logic
#                 white_processed = white.reshape(1, 400, 400, 3)
#                 prob = np.array(model.predict(white_processed)[0], dtype='float32')
#                 ch1 = np.argmax(prob, axis=0)
#                 prob[ch1] = 0
#                 ch2 = np.argmax(prob, axis=0)
#                 prob[ch2] = 0
#                 ch3 = np.argmax(prob, axis=0)
#                 prob[ch3] = 0

#                 # Classify gesture
#                 predicted_char = classify_gesture(ch1, ch2, pts)
#                 latest_prediction = predicted_char
                
#                 # Draw prediction on frame
#                 frame = cv2.putText(frame, f"Predicted: {predicted_char}", 
#                                   (30, 80), cv2.FONT_HERSHEY_SIMPLEX,
#                                   3, (0, 0, 255), 2, cv2.LINE_AA)

#         return frame, predicted_char

#     except Exception as e:
#         print(f"Error in process_frame: {traceback.format_exc()}")
#         return frame, None

# def generate_frames():
#     camera = cv2.VideoCapture(0)
#     while True:
#         success, frame = camera.read()
#         if not success:
#             break
#         else:
#             processed_frame, _ = process_frame(frame)
#             ret, buffer = cv2.imencode('.jpg', processed_frame)
#             frame = buffer.tobytes()
#             yield (b'--frame\r\n'
#                    b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/video_feed')
# def video_feed():
#     return Response(generate_frames(),
#                     mimetype='multipart/x-mixed-replace; boundary=frame')

# @app.route('/get_prediction')
# def get_prediction():
#     global latest_prediction
#     return jsonify({'prediction': latest_prediction if latest_prediction else ''})

# if __name__ == '__main__':
#     app.run(debug=True)
from flask import Flask, Response, render_template, jsonify
import cv2
import math
import numpy as np
from cvzone.HandTrackingModule import HandDetector
from keras.models import load_model
import traceback
import os

app = Flask(__name__)

# Initialize global variables and models
model = load_model('cnn8grps_rad1_model.h5')
white = np.ones((400, 400, 3), np.uint8) * 255  # Changed to 3 channels
cv2.imwrite("white.jpg", white)

# Initialize hand detectors
hd = HandDetector(maxHands=1)
hd2 = HandDetector(maxHands=1)

# Global variable to store latest prediction
latest_prediction = None

# Define finger connections globally
finger_connections = [
    (0, 1, 2, 3, 4),    # Thumb
    (0, 5, 6, 7, 8),    # Index
    (0, 9, 10, 11, 12), # Middle
    (0, 13, 14, 15, 16),# Ring
    (0, 17, 18, 19, 20) # Pinky
]

# Define colors globally
colors = [
    (255, 0, 0),    # Blue for thumb
    (0, 255, 0),    # Green for index
    (0, 255, 255),  # Yellow for middle
    (255, 0, 255),  # Magenta for ring
    (128, 0, 255)   # Purple for pinky
]

def distance(x, y):
    return math.sqrt(((x[0] - y[0]) ** 2) + ((x[1] - y[1]) ** 2))
def classify_gesture(ch1, ch2, pts):
    # Port all the classification logic from original code
    if ch1 == 0:
        ch1 = 'S'
        if pts[4][0] < pts[6][0] and pts[4][0] < pts[10][0] and pts[4][0] < pts[14][0] and pts[4][0] < pts[18][0]:
            ch1 = 'A'
        if pts[4][0] > pts[6][0] and pts[4][0] < pts[10][0] and pts[4][0] < pts[14][0] and pts[4][0] < pts[18][0] and pts[4][1] < pts[14][1] and pts[4][1] < pts[18][1]:
            ch1 = 'T'
        if pts[4][1] > pts[8][1] and pts[4][1] > pts[12][1] and pts[4][1] > pts[16][1] and pts[4][1] > pts[20][1]:
            ch1 = 'E'
        if pts[4][0] > pts[6][0] and pts[4][0] > pts[10][0] and pts[4][0] > pts[14][0] and pts[4][1] < pts[18][1]:
            ch1 = 'M'
        if pts[4][0] > pts[6][0] and pts[4][0] > pts[10][0] and pts[4][1] < pts[18][1] and pts[4][1] < pts[14][1]:
            ch1 = 'N'

    if ch1 == 2:
        if distance(pts[12], pts[4]) > 42:
            ch1 = 'C'
        else:
            ch1 = 'O'

    if ch1 == 3:
        if (distance(pts[8], pts[12])) > 72:
            ch1 = 'G'
        else:
            ch1 = 'H'

    if ch1 == 7:
        if distance(pts[8], pts[4]) > 42:
            ch1 = 'Y'
        else:
            ch1 = 'J'

    if ch1 == 4:
        ch1 = 'L'

    if ch1 == 6:
        ch1 = 'X'

    if ch1 == 5:
        if pts[4][0] > pts[12][0] and pts[4][0] > pts[16][0] and pts[4][0] > pts[20][0]:
            if pts[8][1] < pts[5][1]:
                ch1 = 'Z'
            else:
                ch1 = 'Q'
        else:
            ch1 = 'P'

    if ch1 == 1:
        if (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] > pts[16][1] and pts[18][1] > pts[20][1]):
            ch1 = 'B'
        if (pts[6][1] > pts[8][1] and pts[10][1] < pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]):
            ch1 = 'D'
        if (pts[6][1] < pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] > pts[16][1] and pts[18][1] > pts[20][1]):
            ch1 = 'F'
        if (pts[6][1] < pts[8][1] and pts[10][1] < pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] > pts[20][1]):
            ch1 = 'I'
        if (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] > pts[16][1] and pts[18][1] < pts[20][1]):
            ch1 = 'W'
        if (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]) and pts[4][1] < pts[9][1]:
            ch1 = 'K'
        if ((distance(pts[8], pts[12]) - distance(pts[6], pts[10])) < 8) and (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]):
            ch1 = 'U'
        if ((distance(pts[8], pts[12]) - distance(pts[6], pts[10])) >= 8) and (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]) and (pts[4][1] > pts[9][1]):
            ch1 = 'V'
        if (pts[8][0] > pts[12][0]) and (pts[6][1] > pts[8][1] and pts[10][1] > pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] < pts[20][1]):
            ch1 = 'R'

    # Special characters
    if ch1 in ['1', 'E', 'S', 'X', 'Y', 'B']:
        if (pts[6][1] > pts[8][1] and pts[10][1] < pts[12][1] and pts[14][1] < pts[16][1] and pts[18][1] > pts[20][1]):
            ch1 = 'Space'

    if ch1 in ['E', 'Y', 'B']:
        if (pts[4][0] < pts[5][0]):
            ch1 = 'Next'

    if ch1 in ['Next', 'B', 'C', 'H', 'F']:
        if (pts[0][0] > pts[8][0] and pts[0][0] > pts[12][0] and pts[0][0] > pts[16][0] and pts[0][0] > pts[20][0]) and pts[4][1] < pts[8][1] and pts[4][1] < pts[12][1] and pts[4][1] < pts[16][1] and pts[4][1] < pts[20][1]:
            ch1 = 'Backspace'

    return ch1

def safe_crop(frame, y, h, x, w, offset):
    """Safely crop the frame with bounds checking"""
    height, width = frame.shape[:2]
    
    # Calculate bounds with offset
    y1 = max(0, y - offset)
    y2 = min(height, y + h + offset)
    x1 = max(0, x - offset)
    x2 = min(width, x + w + offset)
    
    if y1 >= y2 or x1 >= x2:
        return None
    
    return frame[y1:y2, x1:x2]

def process_frame(frame):
    global latest_prediction
    try:
        if frame is None or frame.size == 0:
            return frame, None

        frame = cv2.flip(frame, 1)
        hands, image = hd.findHands(frame, draw=False, flipType=True)
        predicted_char = None

        if hands and len(hands) > 0:
            hand = hands[0]
            bbox = hand["bbox"]
            x, y, w, h = bbox
            
            offset = 29
            # Safely crop the image
            image = safe_crop(frame, y, h, x, w, offset)
            
            if image is not None and image.size > 0:
                # Create a white background image with 3 channels
                white = np.ones((400, 400, 3), np.uint8) * 255
                
                try:
                    # Resize image to fit within white background
                    image = cv2.resize(image, (min(w + 2*offset, 400), min(h + 2*offset, 400)))
                    
                    handz, image2 = hd2.findHands(image, draw=False, flipType=True)
                    
                    if handz and len(handz) > 0:
                        hand = handz[0]
                        pts = hand['lmList']
                        
                        # Draw hand skeleton
                        os = ((400 - w) // 2) - 15
                        os1 = ((400 - h) // 2) - 15
                        
                        # Drawing lines for hand skeleton
                        for t in range(0, 4, 1):
                            cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
                                    (pts[t + 1][0] + os, pts[t + 1][1] + os1),
                                    (0, 255, 0), 3)
                        for t in range(5, 8, 1):
                            cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
                                    (pts[t + 1][0] + os, pts[t + 1][1] + os1),
                                    (0, 255, 0), 3)
                        for t in range(9, 12, 1):
                            cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
                                    (pts[t + 1][0] + os, pts[t + 1][1] + os1),
                                    (0, 255, 0), 3)
                        for t in range(13, 16, 1):
                            cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
                                    (pts[t + 1][0] + os, pts[t + 1][1] + os1),
                                    (0, 255, 0), 3)
                        for t in range(17, 20, 1):
                            cv2.line(white, (pts[t][0] + os, pts[t][1] + os1),
                                    (pts[t + 1][0] + os, pts[t + 1][1] + os1),
                                    (0, 255, 0), 3)

                        # Additional hand skeleton connections
                        cv2.line(white, (pts[5][0] + os, pts[5][1] + os1),
                                (pts[9][0] + os, pts[9][1] + os1), (0, 255, 0), 3)
                        cv2.line(white, (pts[9][0] + os, pts[9][1] + os1),
                                (pts[13][0] + os, pts[13][1] + os1), (0, 255, 0), 3)
                        cv2.line(white, (pts[13][0] + os, pts[13][1] + os1),
                                (pts[17][0] + os, pts[17][1] + os1), (0, 255, 0), 3)
                        cv2.line(white, (pts[0][0] + os, pts[0][1] + os1),
                                (pts[5][0] + os, pts[5][1] + os1), (0, 255, 0), 3)
                        cv2.line(white, (pts[0][0] + os, pts[0][1] + os1),
                                (pts[17][0] + os, pts[17][1] + os1), (0, 255, 0), 3)

                        # Draw points
                        for i in range(21):
                            cv2.circle(white, (pts[i][0] + os, pts[i][1] + os1), 2, (0, 0, 255), 1)

                        # Draw fingers with different colors on the main frame
                        lmList = hand["lmList"]
                        for finger, color in zip(finger_connections, colors):
                            for i in range(len(finger) - 1):
                                start_point = (lmList[finger[i]][0], lmList[finger[i]][1])
                                end_point = (lmList[finger[i + 1]][0], lmList[finger[i + 1]][1])
                                cv2.line(frame, start_point, end_point, color, 2)

                        # Ensure white image is 3 channels for prediction
                        if len(white.shape) == 2:
                            white = cv2.cvtColor(white, cv2.COLOR_GRAY2BGR)
                        
                        # Prediction logic
                        white_processed = cv2.resize(white, (400, 400))
                        white_processed = white_processed.reshape(1, 400, 400, 3)
                        prob = np.array(model.predict(white_processed)[0], dtype='float32')
                        ch1 = np.argmax(prob, axis=0)
                        prob[ch1] = 0
                        ch2 = np.argmax(prob, axis=0)
                        prob[ch2] = 0
                        ch3 = np.argmax(prob, axis=0)
                        prob[ch3] = 0

                        # Classify gesture
                        predicted_char = classify_gesture(ch1, ch2, pts)
                        latest_prediction = predicted_char
                        
                        # Draw prediction on frame
                        frame = cv2.putText(frame, f"Predicted: {predicted_char}", 
                                          (30, 80), cv2.FONT_HERSHEY_SIMPLEX,
                                          3, (0, 0, 255), 2, cv2.LINE_AA)

                except Exception as e:
                    print(f"Error processing hand: {str(e)}")

        return frame, predicted_char

    except Exception as e:
        print(f"Error in process_frame: {traceback.format_exc()}")
        return frame, None

def generate_frames():
    camera = cv2.VideoCapture(0)
    while True:
        success, frame = camera.read()
        if not success:
            break
        else:
            processed_frame, _ = process_frame(frame)
            if processed_frame is not None:
                ret, buffer = cv2.imencode('.jpg', processed_frame)
                frame = buffer.tobytes()
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/get_prediction')
def get_prediction():
    global latest_prediction
    return jsonify({'prediction': latest_prediction if latest_prediction else ''})

if __name__ == '__main__':
    app.run(debug=True)