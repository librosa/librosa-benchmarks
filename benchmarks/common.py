from __future__ import annotations

from pathlib import Path
import os
import subprocess
import numpy as np


_REPO_ROOT = Path(__file__).resolve().parents[1]
_CACHE_DIR = _REPO_ROOT / ".cache"
_DATA_DIR = _CACHE_DIR / "librosa-data"
_DATA_REPO = "https://github.com/librosa/data.git"


def ensure_data_repo() -> Path:
    _CACHE_DIR.mkdir(parents=True, exist_ok=True)
    if not _DATA_DIR.exists():
        subprocess.check_call(["git", "clone", "--depth", "1", _DATA_REPO, str(_DATA_DIR)])
    return _DATA_DIR


def get_data_path(relpath: str) -> str:
    data_root = Path(os.environ.get("LIBROSA_DATA_DIR", str(ensure_data_repo())))
    candidate = data_root / relpath
    if not candidate.exists():
        raise FileNotFoundError(f"Could not find benchmark data file: {candidate}")
    return str(candidate)


def warmup(fn, *args, repeats: int = 1, **kwargs):
    for _ in range(repeats):
        fn(*args, **kwargs)


def trim_audio(y: np.ndarray, sr: int, seconds: float) -> np.ndarray:
    n = int(sr * seconds)
    if y.shape[-1] <= n:
        return y
    return y[..., :n]