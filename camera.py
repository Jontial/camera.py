import time
import threading
import winsound
import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def beep():
    winsound.Beep(1000, 300)

cap = cv2.VideoCapture(0)
away_since = None
last_beep = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break

    gray = cv2.equalizeHist(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
    faces = face_cascade.detectMultiScale(gray, 1.2, 4, minSize=(100, 100))
    looking = len(faces) > 0

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    if not looking:
        if away_since is None:
            away_since = time.time()
        if time.time() - away_since > 0.5 and time.time() - last_beep > 1:
            threading.Thread(target=beep, daemon=True).start()
            last_beep = time.time()
    else:
        away_since = None

    text = "Looking" if looking else "LOOKING AWAY"
    color = (0, 255, 0) if looking else (0, 0, 255)
    cv2.putText(frame, text, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
    cv2.imshow("Attention", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()