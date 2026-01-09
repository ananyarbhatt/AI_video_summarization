import cv2
from moviepy.editor import VideoFileClip

def ingest_video(path):
    cap = cv2.VideoCapture(path)
    frames = []
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    idx = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        if idx % fps == 0:
            frames.append(frame)
        idx += 1
    cap.release()
    audio = VideoFileClip(path).audio
    return {"frames": frames, "audio": audio}
