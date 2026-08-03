import librosa
from .common import get_data_path, warmup


class TimeLoad:
    params = [
        [None, 22050],
        [True, False],
    ]
    param_names = ["sr", "mono"]

    def setup(self, sr, mono):
        self.path = get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg")
        warmup(librosa.load, self.path, sr=sr, mono=mono)

    def time_load(self, sr, mono):
        librosa.load(self.path, sr=sr, mono=mono)