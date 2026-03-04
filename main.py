import os
import requests
from gtts import gTTS
from moviepy.editor import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip

# 1. نص الفيديو (يمكنك تغييره لاحقاً)
text_content = "Welcome to your automated daily fact!"

# 2. تحويل النص لصوت
tts = gTTS(text_content, lang='en')
tts.save("voice.mp3")

# 3. جلب فيديو من Pexels
headers = {'Authorization': os.getenv('PEXELS_API')}
url = "https://api.pexels.com"
r = requests.get(url, headers=headers).json()
video_url = r['videos'][0]['video_files'][0]['link']

with open("base_video.mp4", 'wb') as f:
    f.write(requests.get(video_url).content)

# 4. دمج الصوت والفيديو
video = VideoFileClip("base_video.mp4").subclip(0, 5)
audio = AudioFileClip("voice.mp3")
final_video = video.set_audio(audio)
final_video.write_videofile("final_daily_video.mp4", fps=24)
