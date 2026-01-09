import gradio as gr
from main import summarize_video

def run(video, query):
    summarize_video(video, query)
    return "summary.mp4"

gr.Interface(run, ["video", "text"], "video").launch()
