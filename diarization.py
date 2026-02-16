from pyannote.audio import Pipeline

def run_diarization(audio_path, hf_token):
    print("Loading diarization model...")

    pipeline = Pipeline.from_pretrained(
    "pyannote/speaker-diarization-3.1",
    use_auth_token=hf_token
)

    diarization = pipeline(audio_path)

    for turn, _, speaker in diarization.itertracks(yield_label=True):
        print({
            "start": turn.start,
            "end": turn.end,
            "speaker": speaker
        })

if __name__ == "__main__":
    token = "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"
    run_diarization("sample.wav", token)
