from moviepy.editor import ImageSequenceClip

def create_highlight(scored_frames, out="summary.mp4"):
    frames = [f for f, s in scored_frames if s > 0.5]
    if frames:
        clip = ImageSequenceClip(frames, fps=1)
        clip.write_videofile(out)
