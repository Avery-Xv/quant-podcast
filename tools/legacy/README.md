# PodcastKit · 从这里开始

[83 期中英文目录](../../docs/history/original-kit-catalog.md) · [Renee Yao 离线示例](example/README.md) · [英文逐字稿](example/transcript.en.md) · [中文访谈](example/LECTURE-NOTES.zh.md)

只阅读时，解压后用 Markdown 阅读器打开 CATALOG.md 即可。library 保留原库正文和附属材料，原 README 中的 AE 命令、相邻仓库链接是历史说明。原库只有 82 份英文 Markdown，Ronnie Wexler 一期用原有 SRT 补齐，来源写在文件头。example 是另存的独立复现实验，和库中一集重复。只有这期含 360p 完整视频。全包可以离线阅读。

## 推荐方式 · 让 Codex 安装独立 Skill

把本压缩包解压，向新机器上的 Codex 发送下面这句话，并附上解压目录。

> 请阅读 podcast-to-zh/INSTALL.md，检查并补齐依赖，执行 podcast-to-zh/install_codex.py 安装独立 Skill，最后运行安装目录中的 scripts/run.py check 验收。只安装 Skill，保留播客库原位置。

装好后，向 Codex 发送单集英文 YouTube 播客链接即可。若没有自动触发，直接说“用 $podcast-to-zh 处理这个链接”。Codex 负责抓取、写中文完整讲稿、生成索引并验收。已安装的 Skill 不依赖此解压目录。首次安装需要联网。Windows 用 py -3.13，macOS 和 Linux 用 python3.13。

[独立技能安装说明](podcast-to-zh/INSTALL.md) · [工作流程](podcast-to-zh/SKILL.md)

## 备选方式 · 手动运行命令行工具

已安装上述 Skill 时，无需重复执行下方的安装。

安装需要联网。程序不读取 AE、账号、浏览器 Cookie 或旧机器虚拟环境，也不会自动把字幕交给第三方翻译。Python、Node、FFmpeg 和平台相关的 Python、npm 二进制依赖在目标机安装。包中已有版本清单、bgutil 2.0.2 源码和 npm 锁文件，以及 faster-whisper tiny.en 英文权重。应仅在你有权使用这些资料的设备上使用。

1. 安装 Python 3.13、Node.js 24（带 npm）、FFmpeg 7 或以上（含 ffprobe）。将这些命令放入 PATH。macOS 可以用 Homebrew 的 python@3.13、node@24、ffmpeg。Linux 可用系统软件源或官方安装包。Windows 请使用 64 位 Python 3.13、Node.js 和含 ffprobe 的 FFmpeg，解压到短路径如 C:\PodcastKit，避免路径过长。
2. 在解压后的 PodcastKit 文件夹打开终端，执行下方对应命令。安装脚本在包内新建 .venv 并执行示例验收。建议保留至少 2 GB 空间，视频另算。只做有字幕的视频可给 install.py 加 --basic。若 npm 原生依赖无法编译，可用 --skip-provider 跳过 bgutil 服务端，部分视频可能抓不到字幕。
3. 迁移到其他电脑时使用原 ZIP，重新执行安装。不要搬运已安装的 .venv 或 node_modules。清单只校验出厂文件，编辑前可运行 integrity。

### macOS 或 Linux

```bash
python3.13 podcast.py integrity
python3.13 install.py
source .venv/bin/activate
python podcast.py check
```

### Windows PowerShell

```powershell
py -3.13 podcast.py integrity
py -3.13 install.py
.\.venv\Scripts\python.exe -X utf8 podcast.py check
```

Windows 后续用 .\.venv\Scripts\python.exe -X utf8 代替 python。脚本已在 Apple Silicon macOS、Python 3.13 下验证。未在 Windows 和 Linux 实机验证。npm 如需本地编译 canvas，按报错安装对应系统的编译工具及 Cairo、Pango 等开发库。

## 处理一集英文 YouTube 播客

以下用已知示例说明，新一集请替换网址、目录和说话人。目录必须尚不存在，防止覆盖。只处理有权下载的内容。

```bash
python podcast.py fetch episodes/renee "https://www.youtube.com/watch?v=njyBkoK2uHg" --speakers "Ethan Kho × Renee Yao"
```

命令下载英文字幕和最高 720p 的视频、生成英文逐字稿、清理稿、截图、索引与 prompt.txt。没有英文字幕时，完整安装会调用本地 tiny.en。单独转写英文音频可执行 python podcast.py asr interview.mp3。该模型对人名和金融术语可能识别错误。

**翻译需要另配能读写本地文件的 AI 助手。** 让助手读取本集 prompt.txt、clean.txt、video.en.srt 和 INDEX.md，按提示生成同目录的 LECTURE-NOTES.zh.md。包内不含中文大模型或 API 密钥。脚本不会自动发起翻译。换目录后可用 python podcast.py prepare episodes/renee 重新生成带新路径的提示词及中间文件，要求目录里已有 episode.json、video.mp4、video.en.srt。

```bash
python podcast.py finish episodes/renee
```

finish 会按访谈规则修剪超额截图、删除独立广告占位段、验收中文稿并生成单集 README。编辑稿请先备份。验收检查篇幅、章节与截图等格式，不代表译文准确。不要在 example 里直接运行 finish，以免覆盖示例入口。

## 来源和适用范围

scripts 及 prompts 中的讲稿模板、索引、清洗和验收程序来自本机 AE 技能的独立副本，下载与调度入口已改写。bgutil 许可见 vendor/bgutil/LICENSE。模型来自 Systran/faster-whisper-tiny.en。本包用于单集制作，未包含 RSS 订阅、定时更新或批量抓取。原库中未随附的外链媒体仍需要网络访问。
