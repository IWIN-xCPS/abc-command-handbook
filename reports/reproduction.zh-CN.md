# 如何复核手册

[English](reproduction.md)

## 运行手册示例

安装 Berkeley ABC 后，在手册根目录启动 `abc -s`，在 ABC 提示符后粘贴以下命令。示例使用手册附带的 [pilot.blif](../examples/pilot.blif)。

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
cec examples/pilot.blif
```

在这个电路上，ABC 两次都报告 `and = 20`，`lev` 从 7 变为 4。最后的 `cec` 应显示 `Networks are equivalent.`。各项数值的含义见 [`balance` 的对照实验](../docs/zh/commands/balance.md#对照实验)。

## 准备 ABC

固定上游为 [Berkeley ABC · 564d3abc](https://github.com/berkeley-abc/abc/tree/564d3abc8d9b6d68d37e4a588318a4a951d14708)。实测环境为 Windows x64、MSYS2 MinGW64 GCC/G++ 15.2.0、CUDD、pthread 和 Python 3.12，关闭 readline。下载[固定版源代码](https://codeload.github.com/berkeley-abc/abc/tar.gz/564d3abc8d9b6d68d37e4a588318a4a951d14708)，将解压后含 `Makefile` 的文件夹改名为 `abc`，放到手册目录旁边。以下命令均从手册根目录运行。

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

```sh
gcc --version
g++ --version
python --version
python scripts/build_mingw.py ../abc ../abc/abc.exe
```

**Linux / macOS。** 按[上游说明](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/README.md)安装编译工具后，可执行 `make -C ../abc ABC_USE_NO_READLINE=1`。下文将 `../abc/abc.exe` 替换为 `../abc/abc`。平台、编译选项和库版本可能影响可用命令和数值结果。

**构建后核对**

在 PowerShell 输入 `..\abc\abc.exe -s`，在 Linux 或 macOS 的终端输入 `../abc/abc -s`。看到 ABC 提示符后运行下方代码。`alias resyn2` 应列出以 `b; rw; rf;` 开头的优化序列，`print_stats` 应显示 10 个输入、3 个输出和 0 个寄存器。输入 `quit` 返回终端。

```abc
source abc.rc
alias resyn2
read examples/pilot.blif
print_stats
quit
```

## 检查手册

以下检查使用已保存的记录，无需运行 ABC。安装依赖或下载浏览器时需要网络或预先准备的本地软件包。

```sh
python -m pip install -r requirements.txt
python scripts/reference.py --check
python scripts/validate.py
python scripts/preview.py site/index.html
python scripts/release.py dist/ABC-Handbook.zip
```

检查脚本覆盖名称唯一性、英文和中文章节、链接格式、选项行、示例一致性、图解和比较表。核对固定版源码文件和行号时，另运行 `python scripts/validate.py --source ../abc`。浏览器检查需额外安装 Playwright，在网络关闭的上下文中访问本地文件。

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/test_site.py site/index.html
```

## 本地实跑

以下命令只在审阅过脚本、示例与 `abc.rc` 后使用。ABC 脚本可以执行外部操作。工作目录使用可丢弃的副本。核心示例在终端报告核对结果。下列采集与实验命令将新记录写入 `build/`，原始证据保留在 `data/evidence/`。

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

[参数对照测试](../scripts/test_effects.py) 按首页步骤运行示例，并比较真值表位序、SAT 输出拆分、分区、BDD 和 SOP 极性。核心检查比对结论、网络统计和生成文件。参考示例按[验收清单](../data/reference/outcomes.csv)检查输出、统计、求解结论和生成文件，包括子目录。没有选中示例或命令名无效时，检查会报错。若某项未通过，请查看 `failed` 字段。

原始时间、随机模拟和限时启发式结果可变化。比较实验时，将 `build/experiments/measurements.csv` 和 `build/tutorials/tutorials.csv` 分别与归档中的 [205 行测量表](../data/evidence/measurements.csv) 与 [64 行补充表](../data/evidence/tutorials.csv)对照。见 [中文实验说明](../docs/zh/experiments.md)。

## 更新清单

使用独立副本重建历史基线。旧稿清单固定到提交 `8710c4cbdc94d0f309f8ee3fa4f0933a8da3d589`。没有旧稿时，`coverage.py` 使用 [逐稿声明快照](../data/legacy-inventory.json)。更换上游版本时需重新确认身份映射、条件编译、选项翻译和示例结果。

```sh
python scripts/catalog.py ../abc --exe ../abc/abc.exe
python scripts/interfaces.py ../abc
python scripts/coverage.py
python scripts/sources.py ../abc --verify
python scripts/reference.py
```

## 帮助采集与校正

`%ufar` 要先用 `%read` 载入字级设计才能显示帮助。`espresso` 使用独立选项解析器。两者都单独采集并核对选项。`&odc` 的帮助用整数格式打印字符串指针，采集时将该值记作 `omitted`，参数表标注源码初值。若用法首行与参数解析冲突，页面标明校正，原始记录保留在 [usage.json](../data/evidence/usage.json)。
