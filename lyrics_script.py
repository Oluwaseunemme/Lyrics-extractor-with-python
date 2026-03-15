from pydub import AudioSegment
import whisper
import os

input_file = "one-direction-–-night-changes.mp3"
wav_file = "song.wav"
lyrics_file = "lyrics.txt"

#def processTxt(lyricsString):
   
audio = AudioSegment.from_file(input_file)

audio = audio.set_channels(1)       # mono
audio = audio.set_frame_rate(16000) # 16kHz sample rate

audio.export(wav_file, format="wav")

print("Conversion complete.")

print("Loading transcription model...")

model = whisper.load_model("base")

print("Transcribing lyrics...")

result = model.transcribe(wav_file)

files = result["text"]
with open(lyrics_file,'w') as file:
    file.write(files)
