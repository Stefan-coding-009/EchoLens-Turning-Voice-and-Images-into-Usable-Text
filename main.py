"""多媒体信息提取与网络搜索 — 入口."""

import argparse

from config import APP_NAME


def main() -> None:
    parser = argparse.ArgumentParser(description=APP_NAME)
    parser.add_argument(
        "--desktop",
        action="store_true",
        help="启动 PyQt 桌面界面（默认启动 localhost Web）",
    )
    args = parser.parse_args()

    if args.desktop:
        from ui.main_window import run_app

        run_app()
    else:
        from web.app import run_server

        run_server()


if __name__ == "__main__":
    main()
