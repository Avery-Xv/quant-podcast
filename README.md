# Quant Podcast

量化播客检索、中文资料和研究笔记项目，独立运行，不依赖 AE 或第三方翻译 API。

## 内容

- [独立 Skill](quant-podcast/SKILL.md) · [安装说明](quant-podcast/INSTALL.md)
- [原有 83 期播客库](PodcastKit/CATALOG.md)：保留中文讲稿、英文逐字稿及个人资料。
- [补充播客目录](PodcastLibrary/CATALOG.md)：包含额外一期 Ori Ben-Akiva。
- [本次新节目筛选](quant-podcasts/LATEST.md)：三期新节目保存在 quant-podcasts/yt-*。
- [六份研究笔记及实证优先级](RESEARCH-CATALOG.md)。
- verification/：安装后的资料保全和研究笔记验收记录。

本库共 87 期节目目录（83 期历史库、1 期补充、3 期新增），另有原项目示例。三期新增仅完成下载、中文摘要和原创研究笔记，没有全文译稿；research-archive.json 表示研究资料归档，不等于完整翻译完成。所有研究设计均未回测。研究数据可在其他服务器提供。

## 获取与安装

视频和语音模型通过 Git LFS 保存。先安装 Git LFS，再克隆：

```sh
git lfs install
git clone https://github.com/Avery-Xv/quant-podcast.git
cd quant-podcast
git lfs pull
python3.13 quant-podcast/install_codex.py --upgrade
```

依赖环境由安装器创建，不提交虚拟环境、缓存或登录凭据。保留 PodcastKit 工具源文件用于原项目兼容；旧名 podcast-to-zh 的技能安装副本不再包含。

## 内容来源

节目及字幕来源见各集文件与原片链接，原始内容权利归对应权利人。项目收录不意味着取得对第三方内容的再许可；本仓库没有为播客内容额外授予开源许可。
