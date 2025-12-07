
import time, os

MODEL_PATH = "model.pkl"
last = 0
print("Model watcher running...")

while True:
    if os.path.exists(MODEL_PATH):
        m = os.path.getmtime(MODEL_PATH)
        if m != last:
            last = m
            print("model.pkl updated — API will reload automatically.")
    time.sleep(1)
