import librosa
import numpy as np

def extract_audio_features(audio_path):
    y, sr = librosa.load(audio_path)
    return {
        "rms": np.mean(librosa.feature.rms(y=y)),
        "tempo": librosa.beat.tempo(y=y, sr=sr)[0]
    }
