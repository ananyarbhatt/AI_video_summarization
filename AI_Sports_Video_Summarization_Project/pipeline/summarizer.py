from scoring.attention import score_frames
from utils.video_utils import create_highlight

def summarize_video(data, query):
    scores = score_frames(data, query)
    create_highlight(scores)
