import librosa
from .common import get_data_path, trim_audio, warmup


class TimeCQT:
    params = [12, 24]
    param_names = ["bins_per_octave"]

    def setup(self, bins_per_octave):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        self.sr = sr
        warmup(librosa.cqt, self.y, sr=self.sr, bins_per_octave=bins_per_octave)

    def time_cqt(self, bins_per_octave):
        librosa.cqt(self.y, sr=self.sr, bins_per_octave=bins_per_octave)


class TimeYIN:
    def setup(self):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 10.0)
        self.sr = sr
        warmup(librosa.yin, self.y, fmin=65, fmax=2093, sr=self.sr)

    def time_yin(self):
        librosa.yin(self.y, fmin=65, fmax=2093, sr=self.sr)