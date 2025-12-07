#convert videos to mp3
import os
import subprocess


files=os.listdir("videos")
for file in files:
    tutorial_number = file.split(" [")[0].split(" #")[1]
    filename = file.split(" | ")[0]
    print(tutorial_number , filename)
    subprocess.run(["ffmpeg" , "-i" , f"videos/{file}" , f"audios/{tutorial_number}_{filename}.mp3"])        