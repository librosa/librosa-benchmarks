import librosa
from .common import get_data_path, trim_audio, warmup


class TimePipelineMelMFCCDelta:
    def setup(self):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        self.sr = sr

        def _pipeline(y, sr):
            S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
            S_db = librosa.power_to_db(S)
            M = librosa.feature.mfcc(S=S_db, n_mfcc=20)
            D = librosa.feature.delta(M)
            return D

        self._pipeline = _pipeline
        warmup(self._pipeline, self.y, self.sr)

    def time_pipeline(self):
        self._pipeline(self.y, self.sr)