from video_process import VideoProcessor

if __name__ == "__main__":
    video_path = r"D:\Example-Train-video\traffic_2.mp4"
    
    # Instantiate VideoProcessor with the video_path
    video_processor = VideoProcessor(video_path=video_path)
    video_processor.process_video()