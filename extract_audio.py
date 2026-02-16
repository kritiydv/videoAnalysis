import os

def extract_audio(video_path, output_audio="sample.wav"):
    command = f'ffmpeg -i "{video_path}" -vn -acodec pcm_s16le -ar 16000 -ac 1 "{output_audio}"'
    os.system(command)
    print("Audio extracted successfully!")

if __name__ == "__main__":
    extract_audio("meeting.mp4")
