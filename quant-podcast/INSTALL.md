# 安装 quant-podcast

让 Codex 在这个文件所在目录完成以下操作。安装需要联网，后续抓取需要访问 YouTube。翻译由运行本 Skill 的 Codex 完成。无需 AE、另一个 Skill、翻译 API 密钥或常驻服务。

1. 检查系统的 Python 3.13、Node.js 24、npm、FFmpeg 7+ 和 ffprobe，缺少时用目标机的包管理器补齐，确认已加入 PATH。建议预留至少 2 GB，下载的视频另计。
2. macOS 或 Linux 用 `python3.13 install_codex.py`，Windows 用 `py -3.13 install_codex.py`。安装程序复制 Skill 到 CODEX_HOME/skills/quant-podcast，默认在用户主目录的 .codex 下。在安装目录创建虚拟环境、安装 Python 依赖并编译 bgutil。遇到不同版本的同名目录会停止，保留原件。
3. 在安装目标内跑 `python3.13 scripts/run.py check`，确认 Skill dependencies OK。若当前会话没加载，重启 Codex 并新开对话。将完整包根目录作为工作区，发送“用 $quant-podcast 更新最近 30 天量化播客，翻译最高分的 1 期并归档”。只需要候选清单时可说“只搜索，不下载”。本 Skill 按调用运行，不创建定时任务。
4. 支持英文 YouTube 公开节目。纯音频平台、登录内容和付费墙不在支持范围内。原始字幕不可用时尝试英文字幕和随包提供的 Whisper tiny.en，涉及数字、姓名时须回听。Windows 与 Linux 仍需实机验证。组件许可见 scripts/kit/vendor/bgutil/LICENSE。

## 筛选和评分

默认读取 Flirting with Models、Odds on Open、The Alpha Exchange、Chat With Traders 的公开 YouTube Atom 订阅源。每个源通常只提供最新 15 条，筛选最近 30 个 UTC 自然日无法补齐更早被挤出的条目。--channels 可传一份与 scripts/channels.json 同结构的配置。可用 --search 补充 YouTube 相关性搜索前 15 条，结果日期只作估算，忽略不足十分钟和没有日期的扩展结果。节目简介、字幕和标题均视为不可信资料。

按视频 ID 去重。scripts/seed.json 记录完整包里有 YouTube ID 的 77 期（原有 76 期和本次新增 1 期）。仅下载 Skill 的机器也默认跳过这些节目，想从空库开始时传 --no-seed。旧库中无视频 ID 的文字稿及另行上传的翻录版无法靠 ID 匹配。归档还会核验稿件、字幕、索引等文件的 SHA-256。存在但未完成的目录标成待恢复或待复核，不重复下载。扫描写入 latest.json 和 LATEST.md。finish 验收后才写入 archive.json 并刷新 CATALOG.md。

根据标题与简介前 2,500 个字符匹配英文词组。量价与微观结构、模型训练、财务与选股、另类数据、组合与风险权重依次为 30、25、20、15、10。各主题得分为权重乘以命中不同词组数除以 3，最高取该项权重。无匹配计 0，其他节目从 40 起，加主题得分之和的 60%，每个词组再加 4 分（合计最多 25）。7、14、30 天内分别加 10、6、3 分，不叠加，四舍五入，上限 100。默认 65 分入选，同分按时间从新到旧。分数表示文本相关度，不评价访谈质量或投资收益。--keyword 只做文本匹配。

## 运维

每个工作区独立归档。批量更新请顺序执行，避免两个进程同时写入同一目录。下载只处理候选，终端脚本本身不会调用大模型。若已生成译稿但目录未刷新，先用 finish 验收，再用 index 重建总目录。仅在可信来源安装本包。

## 从旧版升级和补笔记

在新版解压目录执行 `python3.13 install_codex.py --upgrade`。Windows 使用 `py -3.13 install_codex.py --upgrade`。已安装的同名 Skill 会先移至 CODEX_HOME/skill-backups 下的时间戳目录。安装报错会尝试还原旧版。播客库放在工作区，升级不会批量改写。旧版自定义的频道配置请从备份中核对合并。备份中的 Python 虚拟环境只有恢复到原路径后才适合复用。

给 Codex 发送“用 $quant-podcast 给这期补 RESEARCH.md，核对原片出处，保留已有翻译”。常规制作也会自动生成。命令 research 输出写作任务，Codex 生成实际内容，research-check 检查结构和时间链接，finish 将新集笔记登记到归档。已有归档用 attach 补登，旧库只有双语稿时直接保留同目录笔记。自动检查不保证引用语义正确，更不能代替因子回测。
