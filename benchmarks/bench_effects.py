import librosa
from .common import get_data_path, trim_audio, warmup


class TimeHPSS:
    def setup(self):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        warmup(librosa.effects.hpss, self.y)

    def time_hpss(self):
        librosa.effects.hpss(self.y)


class TimeTimeStretch:
    params = [0.5, 1.5]
    param_names = ["rate"]

    def setup(self, rate):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 10.0)
        warmup(librosa.effects.time_stretch, self.y, rate=rate)

    def time_time_stretch(self, rate):
        librosa.effects.time_stretch(self.y, rate=rate)