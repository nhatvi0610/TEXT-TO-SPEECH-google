import random
import string
import os
from gtts import gTTS

# Nhập tên file xuất ra
intt = input("Translate the following into English, please enter the output file name: ")

output_folder = "outfile"
os.makedirs(output_folder, exist_ok=True)

# --- Xóa hết file cũ trong outfile ---
for f in os.listdir(output_folder):
    file_path = os.path.join(output_folder, f)
    if os.path.isfile(file_path):
        os.remove(file_path)

# ----- chọn file cần xử lý -----
input_file = "data.txt"

# Đọc nội dung tệp
with open(input_file, "r", encoding="utf-8", errors="ignore") as file:
    content = file.read()

# Xóa ký tự xuống dòng
content = content.replace("\n", " ")

# Tách thành các đoạn (mỗi đoạn tối đa 1 triệu ký tự)
max_length = 1_000_000
segments = []
start = 0
while start < len(content):
    end = start + max_length
    if end >= len(content):
        segments.append(content[start:])
        break
    while end > start and content[end] not in [" ", "\n"]:
        end -= 1
    if end == start:
        end = start + max_length
    segments.append(content[start:end].strip())
    start = end

# Tổng số đoạn
total_segments = len(segments)

# Tạo file mp3 cho từng đoạn
for i, segment in enumerate(segments, start=1):
    print("Processing...", flush=True)
    audio_filename = f"{intt}_{i}.mp3"
    audio_file_path = os.path.join(output_folder, audio_filename)
    tts = gTTS(text=segment, lang='vi')
    tts.save(audio_file_path)

print("-" * 100)
print(f"Completed! All the segments from {input_file} have been processed.")
