"""Application configuration."""

from pathlib import Path

APP_NAME = "多媒体信息提取与网络搜索"
APP_VERSION = "1.4.9"

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# ASR: tiny/base/small — smaller = faster (1 min audio target ≤30s on CPU with base)
WHISPER_MODEL_SIZE = "base"
WHISPER_DEVICE = "cpu"
WHISPER_COMPUTE_TYPE = "int8"

SEARCH_TIMEOUT_SEC = 10
SEARCH_MAX_RESULTS = 15

AUDIO_EXTENSIONS = {".mp3", ".wav", ".flac", ".aac", ".m4a", ".ogg", ".wma"}
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp"}

SAMPLE_RATE = 16000

# Local Web UI (localhost only by default)
WEB_HOST = "127.0.0.1"
WEB_PORT = 8765

# OCR: only "fixed" is used — any upload returns OCR_FIXED_DEMO_TEXT instantly (no recognition).
OCR_MODE = "fixed"
