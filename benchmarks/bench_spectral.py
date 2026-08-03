import librosa
from .common import get_data_path, trim_audio, warmup


class TimeSTFT:
    params = [2048, 4096]
    param_names = ["n_fft"]

    def setup(self, n_fft):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        self.hop = n_fft // 4
        warmup(librosa.stft, self.y, n_fft=n_fft, hop_length=self.hop)

    def time_stft(self, n_fft):
        librosa.stft(self.y, n_fft=n_fft, hop_length=self.hop)


class TimeISTFT:
    params = [2048]
    param_names = ["n_fft"]

    def setup(self, n_fft):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        y = trim_audio(y, sr, 15.0)
        self.hop = n_fft // 4
        self.D = librosa.stft(y, n_fft=n_fft, hop_length=self.hop)
        warmup(librosa.istft, self.D, hop_length=self.hop)

    def time_istft(self, n_fft):
        librosa.istft(self.D, hop_length=self.hop)


class TimeMelSpectrogram:
    params = [64, 128]
    param_names = ["n_mels"]

    def setup(self, n_mels):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        self.sr = sr
        warmup(librosa.feature.melspectrogram, y=self.y, sr=self.sr, n_mels=n_mels)

    def time_melspectrogram(self, n_mels):
        librosa.feature.melspectrogram(y=self.y, sr=self.sr, n_mels=n_mels)


class TimeMFCC:
    params = [20]
    param_names = ["n_mfcc"]

    def setup(self, n_mfcc):
        y, sr = librosa.load(get_data_path("audio/Kevin_MacLeod_-_Vibe_Ace.ogg"), sr=22050)
        self.y = trim_audio(y, sr, 30.0)
        self.sr = sr
        warmup(librosa.feature.mfcc, y=self.y, sr=self.sr, n_mfcc=n_mfcc)

    def time_mfcc(self, n_mfcc):
        librosa.feature.mfcc(y=self.y, sr=self.sr, n_mfcc=n_mfcc)