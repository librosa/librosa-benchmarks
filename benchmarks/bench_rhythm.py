import librosa
from .common import get_data_path, trim_audio, warmup


class TimeOnsetStrength:
    def setup(self):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        self.sr = sr
        warmup(librosa.onset.onset_strength, y=self.y, sr=self.sr)

    def time_onset_strength(self):
        librosa.onset.onset_strength(y=self.y, sr=self.sr)


class TimeBeatTrack:
    def setup(self):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        self.sr = sr
        warmup(librosa.beat.beat_track, y=self.y, sr=self.sr)

    def time_beat_track(self):
        librosa.beat.beat_track(y=self.y, sr=self.sr)


class TimeTempogram:
    def setup(self):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        self.sr = sr
        warmup(librosa.feature.tempogram, y=self.y, sr=self.sr)

    def time_tempogram(self):
        librosa.feature.tempogram(y=self.y, sr=self.sr)