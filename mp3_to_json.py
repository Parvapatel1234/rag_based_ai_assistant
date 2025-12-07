import whisper
import json
import os

model = whisper.load_model("large-v2")
audios = os.listdir("audios")

for audio in audios:
    number = audio.split("_")[0]
    title = audio.split("_")[1].split(" ｜ ")[0]
    
    result=model.transcribe(audio = f"audios/{audio}",
                            language="hi",
                            task="translate",
                            word_timestamps=False )
    
    chunks = []
    for segment in result["segments"]:
        chunk = {
            "start": segment["start"],
            "end": segment["end"],
            "text": segment["text"].strip()
        }
        chunks.append(chunk)

    with open("output.json", "w") as f:
        json.dump(chunks,f) 
