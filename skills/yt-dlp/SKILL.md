---
name: yt-dlp
description: 使用 yt-dlp 下载多平台视频、提取音频或查询视频元信息。仅当用户明确要求下载视频、提取音频或获取视频信息时使用；不要在普通技术讨论出现视频链接时主动打断询问。
---

# yt-dlp 视频下载与音频提取

通过本技能自带的 Python 包装脚本调用 `yt-dlp` 下载视频、提取音频或从文本/文件中提取视频链接。更多命令行组合示例见 [references/examples.md](references/examples.md)。

## 适用边界

- **适用**：用户明确要求下载指定视频/播放列表、提取音轨（MP3/M4A/OPUS/FLAC/WAV）或获取视频元数据（标题、时长、格式列表）。
- **不适用**：对话中只是顺带提及或引用了 YouTube / X / Bilibili 等链接进行讨论，但用户未要求下载或提取音频。

## 脚本用法

所有脚本位于本技能目录的 `scripts/` 下，统一通过 `python3 <本技能目录>/scripts/<脚本名>` 调用（将 `<本技能目录>` 替换为本技能实际路径）：

### 1. `download_video.py`（下载视频 / 查询信息）

```bash
# 下载最佳可用画质（默认仅下载单个视频）
python3 <本技能目录>/scripts/download_video.py "<url>" -o <output_dir>

# 指定画质（best | 1080p | 720p | 480p | audio）
python3 <本技能目录>/scripts/download_video.py "<url>" --quality 720p

# 自定义 yt-dlp 格式选择器
python3 <本技能目录>/scripts/download_video.py "<url>" --format "bestvideo[height<=1080]+bestaudio/best"

# 下载整个播放列表 / 同时写出 .info.json 与缩略图
python3 <本技能目录>/scripts/download_video.py "<url>" --playlist --write-metadata

# 仅查询视频元数据（不下载文件）
python3 <本技能目录>/scripts/download_video.py "<url>" --info-only
```

### 2. `extract_audio.py`（提取音频）

```bash
# 提取为 MP3（默认 192kbps）
python3 <本技能目录>/scripts/extract_audio.py "<url>" -o <output_dir>

# 指定格式与码率（格式：mp3 | m4a | opus | flac | wav）
python3 <本技能目录>/scripts/extract_audio.py "<url>" --format m4a --quality 320

# 提取播放列表音频 / 同时写出元数据与缩略图
python3 <本技能目录>/scripts/extract_audio.py "<url>" --playlist --write-metadata
```

### 3. `extract_urls.py`（从文本、文件或标准输入提取视频链接）

```bash
# 从文本参数提取
python3 <本技能目录>/scripts/extract_urls.py "请下载 https://youtube.com/watch?v=..."

# 从文件提取
python3 <本技能目录>/scripts/extract_urls.py <file_path>

# 从 stdin 管道提取
cat file.txt | python3 <本技能目录>/scripts/extract_urls.py
```

## 工作流程

1. **检查依赖**：确认当前 `python3` 环境已安装 `yt_dlp` Python 包（`python3 -c "import yt_dlp"`）；涉及音频转码或音视频合并时确认 `ffmpeg -version` 可用。
2. **确认需求与参数**：明确目标 URL、动作（下载视频 / 提取音频 / 仅看元信息）、输出目录及是否需要 `--playlist` 或 `--write-metadata`（未指定画质时默认 `best`，音频默认 `mp3` 192kbps）。
3. **执行脚本并汇报**：运行对应脚本，向用户报告输出文件路径与结果；如失败，结合 stderr 定位是依赖缺失、链接不可访问、需 Cookie/鉴权还是网络错误。

## 支持平台与依赖说明

- **常见内置识别域名**：YouTube（`youtube.com` / `youtu.be`）、Twitter/X（`twitter.com` / `x.com` / `video.twimg.com`）、Bilibili（`bilibili.com`）、抖音（`douyin.com`）、TikTok（`tiktok.com`）、Vimeo、Instagram、Facebook（`facebook.com` / `fb.watch`）、Twitch、Dailymotion、Niconico（`nicovideo.jp`）、Reddit、Streamable，以及 `yt-dlp` 支持的其他站点（非上述域名时脚本会提示警告但仍尝试下载）。
- **依赖要求**：
  - `python3` 与第三方 Python 包 `yt-dlp`（`download_video.py` 和 `extract_audio.py` 直接 `import yt_dlp`，仅安装独立 CLI 二进制而不安装 Python 包会导致 `ModuleNotFoundError`；`extract_urls.py` 仅使用 Python 标准库）。安装方式：`pip install yt-dlp`（或 `uv pip install yt-dlp`）。
  - `ffmpeg`：音视频合并与音频转码必需（macOS：`brew install ffmpeg`；Debian/Ubuntu：`apt install ffmpeg`）。
