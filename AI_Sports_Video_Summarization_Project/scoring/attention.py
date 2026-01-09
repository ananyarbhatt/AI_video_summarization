from features.visual import extract_visual_features
from features.text import extract_text

def score_frames(data, query):
    scored = []
    for f in data["frames"]:
        score = 1  # placeholder
        scored.append((f, score))
    return scored
