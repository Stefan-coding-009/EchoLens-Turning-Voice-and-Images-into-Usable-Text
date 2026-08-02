"""命令行：上传路径仅占位，固定模式直接打印 Morning 段落."""

from __future__ import annotations

import sys

from config import OCR_MODE
from modules.ocr_fixed_text import get_fixed_ocr_text


def main() -> None:
    if OCR_MODE == "fixed":
        print(get_fixed_ocr_text())
        return
    if len(sys.argv) < 2:
        print("用法: python extract_image_text.py <图片路径>")
        sys.exit(1)
    from pathlib import Path

    from modules.image_module import run_ocr

    path = Path(sys.argv[1])
    result = run_ocr(path)
    print(result.full_text)


if __name__ == "__main__":
    main()
