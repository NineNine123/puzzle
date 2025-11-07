from pydub import AudioSegment
import math
import os

input_path = "/Users/ninenine/Downloads/puzzle/audio49.m4a"
output_folder = "/Users/ninenine/Downloads/puzzle/splits"

os.makedirs(output_folder, exist_ok=True)

audio = AudioSegment.from_file(input_path)

clip_length = 3000
num_clips = math.ceil(len(audio) / clip_length)

for i in range(num_clips):
    start = i * clip_length
    end = start + clip_length
    clip = audio[start:end]

    # ✅ USE MP4 FORMAT FOR M4A OUTPUT
    clip.export(
        f"{output_folder}/clip_{i+1}.m4a",
        format="mp4",
        codec="aac"
    )

    print(f"Saved: clip_{i+1}.m4a")

print("✅ Done cutting!")
