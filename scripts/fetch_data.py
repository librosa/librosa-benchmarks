from pathlib import Path
import subprocess


REPO_ROOT = Path(__file__).resolve().parents[1]
CACHE_DIR = REPO_ROOT / ".cache"
DATA_DIR = CACHE_DIR / "librosa-data"
DATA_REPO = "https://github.com/librosa/data.git"


def ensure_data_repo() -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    if not DATA_DIR.exists():
        subprocess.check_call(["git", "clone", "--depth", "1", DATA_REPO, str(DATA_DIR)])
    else:
        subprocess.check_call(["git", "-C", str(DATA_DIR), "fetch", "origin", "--depth", "1"])
        subprocess.check_call(["git", "-C", str(DATA_DIR), "reset", "--hard", "origin/main"])

    return DATA_DIR


if __name__ == "__main__":
    path = ensure_data_repo()
    print(f"librosa/data available at {path}")