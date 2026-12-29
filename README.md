# CSV 表头预检 1.0.0

**[下载 csv-header-1.0.0.zip](https://github.com/phonru/csv-header/raw/refs/heads/main/releases/csv-header-1.0.0.zip)**　下载后先解压，再使用 Python 3.10 或更新版本。

导入 CSV 前检查同名列。Python 的 DictReader 遇到重复键会覆盖先前的值。这里用 csv.reader 直接检查第一条记录，保留每次出现的列号。全程本地只读。

Windows PowerShell 在解压后的目录中运行，需 Python 3.10 或更新版本，无第三方依赖。

```powershell
python headercheck.py example.csv
python headercheck.py --trim example.csv
python -m unittest discover -v
```

示例输出 `{"duplicates": {"domain": [1, 3]}}`。退出码 1 表示检测出重复列，0 表示没有重复，2 表示参数、读取或解析错误。列号从 1 开始。默认区分大小写并保留空白，`--trim` 忽略列名两端的空白。多个空列名也会报重复。可将输出接入导入前的自动检查。

支持 UTF-8（含 BOM）及逗号分隔，识别引号内逗号和换行。不推断分隔符，不改名、不修复文件，也不检查正文记录。整个文件须为合法 UTF-8，解码器可能预读正文。解析遵循 Python csv 严格模式，单字段大小受解释器限制，本机超过 131072 字符时报错。

本机 Windows + Python 3.13.9 的 6 项命令行测试通过。独立复核覆盖只读文件、BOM、空白处理和过长字段。若出现多种分隔符的实际需求，可增加显式选项。

在仓库根目录执行 `python build.py` 可重建 ZIP。

## 许可

Copyright (c) 2026 phonru

本项目采用 [MIT + NO CLAUDE License（MITNC-1.0）](LICENSE)。这是带有 Anthropic 排除条款的源码可用许可证。使用和再分发须遵守完整许可，包括第 2 条及其独立用户例外。第三方软件和标准保留各自的权利与条款。

Source available under [MITNC-1.0](LICENSE), with an Anthropic exclusion. See the [original license text](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE).
