# 如何复核手册 · Reproducibility

**只想运行第一段代码？** 已有 Berkeley ABC 时，直接用手册附带的 `abc.rc` 和 `examples/`，按 [README](../README.md) 的首次运行步骤操作。仅阅读 HTML 时，无需在本机编译 ABC 或安装 Python。

**Trying your first command?** If you have Berkeley ABC, use the packaged `abc.rc` and `examples/` and follow the [first run](../README.md). Reading the HTML file requires no local ABC build or Python installation.

## 准备 ABC · Set up ABC

固定上游为 [Berkeley ABC · 564d3abc](https://github.com/berkeley-abc/abc/tree/564d3abc8d9b6d68d37e4a588318a4a951d14708)。实测环境为 Windows x64、MSYS2 MinGW64 GCC/G++ 15.2.0、CUDD、pthread 和 Python 3.12，关闭 readline。下载[固定版源代码](https://codeload.github.com/berkeley-abc/abc/tar.gz/564d3abc8d9b6d68d37e4a588318a4a951d14708)，将解压后含 `Makefile` 的文件夹改名为 `abc`，放到手册目录旁边。以下命令均从手册根目录运行。

The recorded build used Windows x64, MSYS2 MinGW64 GCC/G++ 15.2.0, CUDD, pthread and Python 3.12, with readline disabled. Extract the [pinned source archive](https://codeload.github.com/berkeley-abc/abc/tar.gz/564d3abc8d9b6d68d37e4a588318a4a951d14708). Rename the folder containing `Makefile` to `abc` and place it next to the handbook folder. Run the shell commands below from the handbook root.

```text
workspace/
  abc/
    Makefile
    abc.rc
    i10.aig
    src/
  ABC-Handbook/
    README.md
    abc.rc
    examples/
    scripts/
```

**Windows / MinGW64。** 需要编译时，先确认当前终端能调用 `gcc`、`g++` 和 `python`。构建脚本在临时目录编译上游源文件，目标 `../abc/abc.exe` 必须尚不存在。已有目标版本时跳过编译。

**Windows / MinGW64.** If you need a build, first check that `gcc`, `g++` and `python` are on PATH. The builder compiles objects in a temporary directory and requires an unused output path. Skip this step if you already have the matching executable.

```sh
gcc --version
g++ --version
python --version
python scripts/build_mingw.py ../abc ../abc/abc.exe
```

**Linux / macOS。** 按[上游说明](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/README.md)安装编译工具后，可执行 `make -C ../abc ABC_USE_NO_READLINE=1`。下文将 `../abc/abc.exe` 替换为 `../abc/abc`。平台、编译选项和库版本可能影响可用命令和数值结果。

**Linux / macOS.** Set up the build tools described in the [upstream instructions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/README.md), then run `make -C ../abc ABC_USE_NO_READLINE=1`. Substitute `../abc/abc` for `../abc/abc.exe` below. Platforms, build flags and library versions can change available commands and results.

**构建后核对 · Check the executable**

在 PowerShell 输入 `..\abc\abc.exe -s`，在 Linux 或 macOS 的终端输入 `../abc/abc -s`。看到 ABC 提示符后运行下方代码。`alias resyn2` 应列出以 `b; rw; rf;` 开头的优化序列，`print_stats` 应显示 10 个输入、3 个输出和 0 个寄存器。输入 `quit` 返回终端。

Start `..\abc\abc.exe -s` in PowerShell or `../abc/abc -s` on Linux or macOS. Enter the following at the ABC prompt. Expect an expansion beginning with `b; rw; rf;` for `alias resyn2` and ten inputs, three outputs and zero registers for `print_stats`. Use `quit` to return to the terminal.

```abc
source abc.rc
alias resyn2
read examples/pilot.blif
print_stats
quit
```

## 检查手册 · Check the handbook

以下检查使用已保存的记录，无需运行 ABC。安装依赖或下载浏览器时需要网络或预先准备的本地软件包。

The checks below use saved records and run without ABC. Installing dependencies or downloading the browser requires network access or a local package cache.

```sh
python -m pip install -r requirements.txt
python scripts/reference.py --check
python scripts/validate.py
python scripts/preview.py site/index.html
python scripts/release.py dist/ABC-Handbook.zip
```

检查脚本覆盖名称唯一性、英文和中文章节、链接格式、选项行、示例一致性、图解和比较表。核对固定版源码文件和行号时，另运行 `python scripts/validate.py --source ../abc`。浏览器检查需额外安装 Playwright，在网络关闭的上下文中访问本地文件。

These checks cover identity, language parity, link structure, options, examples, diagrams and comparison tables. Add `--source ../abc` to `validate.py` to check source files and line ranges. Install Playwright for network-isolated browser checks.

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/test_site.py site/index.html
```

## 本地实跑 · Local replay

以下命令只在审阅过脚本、示例与 `abc.rc` 后使用。ABC 脚本可以执行外部操作。工作目录使用可丢弃的副本。核心示例在终端报告核对结果。下列采集与实验命令将新记录写入 `build/`，原始证据保留在 `data/evidence/`。

Run these commands only on reviewed scripts and inputs in a scratch copy. ABC command files can invoke external programs. Core checks print results to the terminal. The capture and experiment commands shown below save new logs under `build/`, keeping `data/evidence/` intact.

```sh
python scripts/validate.py --source ../abc
python scripts/probe_reference.py ../abc ../abc/abc.exe --output build/usage.json
python scripts/test_effects.py ../abc/abc.exe
python scripts/check_core.py --source ../abc --abc ../abc/abc.exe
python scripts/reference_runs.py ../abc ../abc/abc.exe --output build/reference.json
python scripts/experiments.py ../abc ../abc/abc.exe --out build/experiments
python scripts/teach.py ../abc ../abc/abc.exe --out build/tutorials
```

手册根目录与 ABC 源码根目录的 `abc.rc` 应保持一致。以 LF 换行计算，固定配置的 SHA-256 为 `bbb7cc9c0c7015baa7e83b92c48f7123a4984fc89360ea95b7f4e2087f37fbde`。帮助采集只调用已检查的用法路径。`&if -h` 和 `&genadder -h` 都会触发操作。查看这两个命令的用法时，在固定版中使用 `&if -?` 和 `&genadder -?`。帮助中的联系地址已遮盖，`&force` 的引文在上游源码中含 U+FFFD，归档时将该字符改为空格。

The two `abc.rc` copies should match the SHA-256 digest above with LF line endings. The help collector uses reviewed queries. On the pinned build, use `&if -?` and `&genadder -?` to request usage. In both commands `-h` triggers an operation. Captured contact addresses are masked. The `&force` citation contains U+FFFD in the upstream source. The archive substitutes a space for that character.

[参数对照测试](../scripts/test_effects.py) 按首页步骤运行示例，并比较真值表位序、SAT 输出拆分、分区、BDD 和 SOP 极性。核心检查比对结论、网络统计和生成文件。参考示例按[验收清单](../data/reference/outcomes.csv)检查输出、统计、求解结论和生成文件，包括子目录。没有选中示例或命令名无效时，检查会报错。若某项未通过，请查看 `failed` 字段。

原始时间、随机模拟和限时启发式结果可变化。比较实验时，将 `build/experiments/measurements.csv` 和 `build/tutorials/tutorials.csv` 分别与归档中的 [205 行测量表](../data/evidence/measurements.csv) 与 [64 行补充表](../data/evidence/tutorials.csv)对照。见 [中文实验说明](../docs/zh/experiments.md) 和 [English notes](../docs/en/experiments.md)。

The option checks replay the first example and exercise truth-table ordering, SAT splitting, partitioning, BDD conversion and SOP polarity. The core runner checks outcomes and selected measurements or artifacts. Reference runs check required output, statistics, verdicts and generated files in all subdirectories against the [manifest](../data/reference/outcomes.csv). Unknown or empty selections fail. Inspect any `failed` records.

Compare `build/experiments/measurements.csv` and `build/tutorials/tutorials.csv` with the matching files in `data/evidence/`. Use metrics and verdicts because timings, random simulation and time-limited searches can vary.

## 更新清单 · Refreshing the inventory

使用独立副本重建历史基线。旧稿清单固定到提交 `8710c4cbdc94d0f309f8ee3fa4f0933a8da3d589`。没有旧稿时，`coverage.py` 使用 [逐稿声明快照](../data/legacy-inventory.json)。更换上游版本时需重新确认身份映射、条件编译、选项翻译和示例结果。

Run the following only in a separate checkout to refresh baseline records. A new upstream revision needs a fresh identity, flag and evidence review. The historical migration baseline and [live catalog](../data/catalog.csv) serve different purposes.

```sh
python scripts/catalog.py ../abc --exe ../abc/abc.exe
python scripts/interfaces.py ../abc
python scripts/coverage.py
python scripts/sources.py ../abc --verify
python scripts/reference.py
```

## 帮助采集与校正 · Capturing and correcting help

`%ufar` 要先用 `%read` 载入字级设计才能显示帮助。`espresso` 使用独立选项解析器。两者都单独采集并核对选项。`&odc` 的帮助用整数格式打印字符串指针，采集时将该值记作 `omitted`，参数表标注源码初值。若用法首行与参数解析冲突，页面标明校正，原始记录保留在 [usage.json](../data/evidence/usage.json)。

The probe loads a word-level design before asking `%ufar` for help. It also queries the independent `espresso` parser. Both option lists receive separate checks. In `&odc` a format mismatch prints a varying integer for verbosity, so the capture uses `omitted` and the table identifies the source default. Corrected synopses are labeled. The captured text remains available in [usage.json](../data/evidence/usage.json).
