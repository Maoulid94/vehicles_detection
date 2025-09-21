import yt_dlp

video_url = "https://youtu.be/uDdYHTtvzrI"

ydl_opts = {
    'format': 'best',  # best quality
    'outtmpl': 'downloaded_video.%(ext)s',  # output filename
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([video_url])
