# EVENT · 重大事件驱动

按披露时间跟踪重大资本事件，区分公告进展与交易反馈。

| 版本或快照日 | 状态 | 文件 |
|---|---|---|
| V4.3.2 | 冻结测试版，默认导出 | [密文](prompts/event/v4.3.2/prompt.enc) · [元数据](prompts/event/v4.3.2/metadata.json) |
| 2026-12-13 | 研究快照 | [密文](prompts/event/snapshot-2026-12-13/prompt.enc) · [元数据](prompts/event/snapshot-2026-12-13/metadata.json) |

V4.3.2 沿用本次研究的统一版本号。此次归档保留旧版与基线，不变更执行程序或定时任务。

## 项目范围

本项目提供加密策略文本、版本记录和本地校验工具。尚未包含全市场自动筛选引擎。

## 本地使用

需要 Python 3.10 或以上版本。先检查密文完整性并运行测试。项目只收录 EVENT。研究结果与实际成交收益分开记录。

```bash
python3 prompt_vault.py verify
python3 -m unittest discover -s tests
```

持钥者可在可信电脑上离线解密。以下命令默认只导出当前版本。需要历史版本时追加 `--history`。输出目录必须位于仓库外且尚不存在。密钥由持有人单独保管，请勿提交密钥、解密文本或明文差异。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install cryptography
.venv/bin/python prompt_vault.py unlock --key "$HOME/Downloads/SignalLab-Recovery-Key.txt" --out "$HOME/SignalLab-EVENT"
```

[版本索引](prompts/registry.json)按原文 SHA-256 区分版本。原文未变时沿用已有密文，版本目录路径参与认证。不要移动密文或重复使用 nonce。此项目采用独立提交历史。
