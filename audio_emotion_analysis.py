import librosa
import numpy as np
from sklearn.preprocessing import StandardScaler

def extract_features(audio_path):
    y, sr = librosa.load(audio_path, sr=None)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    return np.mean(mfcc.T, axis=0)

def analyze_audio_emotion(audio_path):
    features = extract_features(audio_path)
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features.reshape(-1, 1)).flatten()
    emotion = "Happy" if np.mean(features_scaled) > 0 else "Sad"
    return emotion
