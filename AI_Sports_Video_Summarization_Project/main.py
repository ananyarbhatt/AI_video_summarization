from pipeline.video_ingest import ingest_video
from pipeline.summarizer import summarize_video

if __name__ == "__main__":
    video_path = "sample.mp4"
    query = "show all boundaries"
    data = ingest_video(video_path)
    summarize_video(data, query)
