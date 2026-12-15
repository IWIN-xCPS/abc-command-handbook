# ABC Command Handbook

[中文手册](docs/zh/index.md) · [English handbook](docs/en/index.md) · [学习路线](docs/zh/paths.md) · [Learning paths](docs/en/paths.md)

想让电路少用几个逻辑门，或让信号少走几层？这本手册用小电路讲解 [Berkeley ABC](https://github.com/berkeley-abc/abc) 的命令。搜 `rewrite`、`&if -K 4` 或“反例”，就能看到命令的用途、例子和结果。

Want fewer gates or a shorter path through your circuit? Explore [Berkeley ABC](https://github.com/berkeley-abc/abc) with small examples. Search for `rewrite`, `&if -K 4` or “counterexample” to see when a command helps and how to read its output.

## 选择阅读方式 · Choose how to read

| 拿到的文件 · What you have | 从哪里开始 · Where to start |
| --- | --- |
| `ABC-Handbook.html` | 双击打开，点“运行示例”下载示例。Open the file in a browser and download the examples from **Run examples**. |
| `ABC-Handbook.zip` | 解压后打开其中的 `ABC-Handbook.html`，示例已在 `examples/`。Extract the archive and open the included HTML file. The examples are in `examples/`. |
| Git 仓库或 GitHub 自动打包的源码 · Git checkout or source archive | 直接阅读[中文目录](docs/zh/index.md)，或[生成离线网页](#build)。Read the [English index](docs/en/index.md) or [build the offline reader](#build). |

初次使用 ABC，可以从[学习路线](docs/zh/paths.md)和[术语表](docs/zh/glossary.md)开始。阅读手册无需安装 ABC，运行命令请先[准备 Berkeley ABC](reports/reproduction.md)。

Start with the [learning paths](docs/en/paths.md) and [glossary](docs/en/glossary.md). You only need [Berkeley ABC](reports/reproduction.md) to run the commands.

## 从一个问题开始 · Start with a question

| 想做什么 | Task | 中文 | English |
| --- | --- | --- | --- |
| 读入设计，检查表示 | Load a design and inspect its representation | [read](docs/zh/commands/read.md) · [print_stats](docs/zh/commands/print_stats.md) | [read](docs/en/commands/read.md) · [print_stats](docs/en/commands/print_stats.md) |
| 减少与节点或缩短路径 | Reduce AND count or depth | [rewrite](docs/zh/commands/rewrite.md) · [balance](docs/zh/commands/balance.md) | [rewrite](docs/en/commands/rewrite.md) · [balance](docs/en/commands/balance.md) |
| 区分普通网络和 GIA | Choose the right workspace | [&get](docs/zh/commands/gia-get.md) · [&ps](docs/zh/commands/gia-ps.md) · [&put](docs/zh/commands/gia-put.md) | [&get](docs/en/commands/gia-get.md) · [&ps](docs/en/commands/gia-ps.md) · [&put](docs/en/commands/gia-put.md) |
| 比较四输入 LUT 的映射结果 | Compare four-input LUT mappings | [if](docs/zh/commands/if.md) · [&if](docs/zh/commands/gia-if.md) | [if](docs/en/commands/if.md) · [&if](docs/en/commands/gia-if.md) |
| 检查等价性或寻找时序反例 | Check equivalence or find a failing trace | [cec](docs/zh/commands/cec.md) · [pdr](docs/zh/commands/pdr.md) | [cec](docs/en/commands/cec.md) · [pdr](docs/en/commands/pdr.md) |

## 一个例子 · A first example

`balance` 能让电路的最长路径变短吗？先看下面两个 `print_stats` 的结果。想亲自试试，在包含 `examples/` 的目录启动 `abc -s`，把这几行粘贴到 ABC 提示符下。

Can `balance` shorten the longest path? Compare the two `print_stats` results below. To try it, start `abc -s` in the folder containing `examples/` and paste these lines at the ABC prompt.

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
cec examples/pilot.blif
```

| 命令 · Command | 输出 · Output | 如何理解 · Meaning |
| --- | --- | --- |
| 第一次 · First `print_stats` | `and = 20`, `lev = 7` | 20 个二输入与节点，最长路径 7 层 · 20 two-input ANDs, seven levels |
| 第二次 · Second `print_stats` | `and = 20`, `lev = 4` | 节点数不变，最长路径少 3 层 · Same AND count, three fewer levels |
| `cec` | `Networks are equivalent.` | 原电路与当前结果的组合功能相同 · The original circuit and the current network agree on all inputs |

这里最长路径少了三层，与节点数保持不变。最后用 [`cec`](docs/zh/commands/cec.md) 确认新旧电路的输出始终相同。

The longest path is three levels shorter, with the same number of AND gates. [`cec`](docs/en/commands/cec.md) confirms that both circuits produce the same outputs for every input.

## 更多资料 · More resources

[全部命令 · Catalog](data/catalog.csv) · [示例与环境 · Setup](reports/reproduction.md) · [手册范围 · Scope](reports/coverage.md) · [贡献指南 · Contributing](CONTRIBUTING.md)

<a id="build"></a>

## 从源码构建离线手册 · Build the offline reader

在源码根目录用 Python 3.12 运行以下命令。Run these commands from the source directory with Python 3.12.

```sh
python -m pip install -r requirements.txt
python scripts/preview.py site/index.html
```

双击生成的 `site/index.html` 即可阅读。Open the generated `site/index.html` in a browser.


手册采用 [MIT](LICENSE)。ABC 随附的帮助和输出保留[上游版权声明](ABC-COPYRIGHT.txt)。本项目为独立参考资料。  
The handbook uses the [MIT license](LICENSE). See the [upstream notice](ABC-COPYRIGHT.txt) for ABC material. This is an independent reference.
