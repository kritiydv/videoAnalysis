import whisper

def transcribe_audio(file_path):
    print("Loading model...")
    model = whisper.load_model("base")  # use base for now

    print("Transcribing...")
    result = model.transcribe(file_path)

    print("Transcript:")
    print(result["text"])

if __name__ == "__main__":
    transcribe_audio("sample.wav")
