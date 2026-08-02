# 多媒体信息提取与网络搜索程序

基于需求规格说明书 V1.0 实现的桌面应用：本地音频 ASR、图片 OCR、关键信息抽取与联网搜索。

## 环境要求

- Python 3.10+（已在 Python 3.14 / Windows 11 下验证依赖可安装）
- 若 `pip install -r requirements.txt` 报错，请使用 `py -3.12` 等稳定版本创建虚拟环境
- Windows 10/11（64 位）或 macOS 12+
- 麦克风 / 摄像头（可选，用于录音与拍照）

## 安装

```bash
cd Info
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

首次运行会下载 **Whisper** 与 **EasyOCR** 模型，可能需要几分钟，请保持网络畅通（仅模型下载；日常提取在本地完成）。

## 运行

**浏览器 localhost（默认）：**

```bash
python main.py
# 或双击 start_web.bat（Windows）
# 或
python run_web.py
```

默认地址：**http://127.0.0.1:8765** 或 **http://localhost:8765**（必须带端口 `:8765`）。**无需登录账号**；若打不开，请先确认终端里已出现 `Running on http://127.0.0.1:8765` 且不要关闭该窗口。

桌面 PyQt 界面：

```bash
python main.py --desktop
```

## 功能对照

| 模块 | 实现 |
|------|------|
| 音频 | 导入 MP3/WAV/FLAC/AAC/M4A；麦克风录音；faster-whisper 转写带时间戳 |
| 图片 | 导入常见格式；剪贴板粘贴；摄像头拍照；EasyOCR（中英）+ 文字框坐标 |
| 信息抽取 | jieba 分词/关键词 + 正则（实体、时间、金额、URL、邮箱、电话等） |
| 翻译 | 简中 ↔ 繁中（OpenCC，本地）；含英语时联网翻译 |
| 搜索 | DuckDuckGo HTTPS；选中片段 / 一键综合搜索；超时 10 秒 |
| 隐私 | 转写与 OCR 均在本地；仅用户触发搜索时访问网络 |
| 离线 | 断网时可提取并保存 JSON；搜索会提示网络失败 |

## 项目结构

```
main.py
config.py
modules/
  audio_module.py    # 录音、Whisper ASR
  image_module.py    # OCR、摄像头
  extraction.py      # 关键信息抽取
  search_module.py   # 网络搜索
ui/
  main_window.py     # PyQt6 界面
```

## 验收提示

- **V-01 / V-02**：识别率取决于录音清晰度、Whisper 模型大小（可在 `config.py` 调整 `WHISPER_MODEL_SIZE`）及图片质量。
- **V-06**：可在断网状态下完成导入与转写/OCR，用抓包或防火墙验证无多余外连（搜索除外）。

## 许可证

仅供学习与内部使用；第三方模型与库遵循各自许可证。
