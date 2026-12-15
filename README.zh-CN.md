# ABC 命令手册

这本手册收录了 **827 个 [Berkeley ABC](https://github.com/berkeley-abc/abc) 命令**。读逻辑综合或形式验证脚本时，可以直接用脚本里的一行查命令、看参数、读懂输出。

**[在线阅读](https://iwin-xcps.github.io/abc-command-handbook/)** · [命令索引](docs/zh/index.md) · [学习路线](docs/zh/paths.md) · [术语表](docs/zh/glossary.md) · [对照实验](docs/zh/experiments.md) · [离线阅读](#离线阅读) · [English](README.md)

## 脚本里这一行是什么意思？

打开[网页版](https://iwin-xcps.github.io/abc-command-handbook/)，点击右上角的 **中文**。把 `&if -K 4` 粘贴到搜索框，按回车，或直接打开 [`&if` 手册页](https://iwin-xcps.github.io/abc-command-handbook/commands/gia-if.html)。查阅手册无需安装 ABC。

[![在离线阅读器中搜索整行命令，打开 &if 手册页，查看四输入查找表图解、参数、易错点和源码入口。](docs/assets/reader-zh.png)](docs/zh/commands/gia-if.md)

| 遇到的问题 | 去哪里查 |
| --- | --- |
| `&` 能省略吗？ | 看[何时用](docs/zh/commands/gia-if.md#何时用)，先确认电路在哪个工作区。`&if` 读取 GIA 图，[`if`](docs/zh/commands/if.md) 读取普通工作区的当前网络。 |
| `-K 4` 限制了什么？ | 查[参数表](docs/zh/commands/gia-if.md#参数)，它限定了每张查找表（LUT）的输入上限。在阅读器里切换 `K = 3` 和 `K = 4`，可以看到同一个表达式如何划分成查找表。 |
| `&ps` 为什么打印了两个深度？ | 对照[快速上手](docs/zh/commands/gia-if.md#快速上手)读输出。第一个 `lev` 表示底层逻辑图的深度，`Mapping` 行里的 `lev` 才是查找表的层数。 |

**遇到缩写怎么办？** 搜索 `rwz` 会打开 [`rewrite`](docs/zh/commands/rewrite.md#何时用)。手册附带的 [`abc.rc`](abc.rc) 把它定义为 `rewrite -z`。[参数表](docs/zh/commands/rewrite.md#参数)解释了为什么即使节点数不变，重写仍可能对后续优化有帮助。

## 按任务找命令

| 想做什么 | 从这些命令开始 |
| --- | --- |
| 读入电路并检查逻辑结构 | [`read`](docs/zh/commands/read.md) · [`strash`](docs/zh/commands/strash.md) · [`print_stats`](docs/zh/commands/print_stats.md) |
| 减少逻辑门或缩短路径 | [`rewrite`](docs/zh/commands/rewrite.md) · [`balance`](docs/zh/commands/balance.md) · [`resyn2`](docs/zh/commands/resyn2.md) |
| 在普通网络和 GIA 工作区之间传递电路 | [`&get`](docs/zh/commands/gia-get.md) · [`&ps`](docs/zh/commands/gia-ps.md) · [`&put`](docs/zh/commands/gia-put.md) |
| 将逻辑映射到 FPGA 查找表 | [`if`](docs/zh/commands/if.md) · [`&if`](docs/zh/commands/gia-if.md) |
| 验证等价性或寻找反例 | [`cec`](docs/zh/commands/cec.md) · [`sat`](docs/zh/commands/sat.md) · [`pdr`](docs/zh/commands/pdr.md) |

## 图解命令

[797 个命令](reports/coverage.zh-CN.md)配有双语图解。在线版和离线版还为 50 个核心命令提供交互示例。

- [`strash`](https://iwin-xcps.github.io/abc-command-handbook/commands/strash.html) · 交换输入和反转一条边，哪种情况还能共享与节点？
- [`bmc`](https://iwin-xcps.github.io/abc-command-handbook/commands/bmc.html) · 逐帧跟踪两个寄存器，看看为什么要多查一帧才能看到反例。
- [`&ps`](https://iwin-xcps.github.io/abc-command-handbook/commands/gia-ps.html) · 对照同一份报告里的图深度和 LUT 深度。

## 网页预览

从首页按任务找命令，粘贴整行脚本，或直接进入某一节教程。按 `/` 聚焦搜索框，用方向键选择结果。可以试试“降低深度”或 `rwz`。

用 Python 3.12 在仓库根目录执行以下命令。输出目录需为空或尚未创建。

```sh
python -m pip install -r requirements.txt
python scripts/website.py build/web
```

打开 `build/web/index.html`。每条命令在 `commands/` 下都有独立页面，例如 `commands/gia-if.html`。也可以从网站首页下载单文件离线版。

## 离线阅读

在[网页版首页](https://iwin-xcps.github.io/abc-command-handbook/)底部点击 **下载离线手册**，用浏览器打开 `ABC-Handbook.html`。首次打开默认显示英文，点 **中文** 即可切换。在“运行示例”中可下载配套电路。

克隆仓库或下载 GitHub 源码后，可以直接阅读 [Markdown 手册](docs/zh/index.md)。若要生成带搜索功能的离线网页，在仓库根目录用 Python 3.12 运行以下命令。

```sh
python -m pip install -r requirements.txt
python scripts/preview.py site/index.html
```

用浏览器打开 `site/index.html` 即可阅读，无需安装 ABC 或启动服务器。

## 覆盖范围与贡献

[查看命令目录](data/catalog.csv)或[了解统计口径](reports/coverage.zh-CN.md)。827 个条目中，594 个配有共 644 个实测示例，215 个需要额外输入或准备，18 个仅作说明。手册对应 [ABC 564d3abc](https://github.com/berkeley-abc/abc/tree/564d3abc8d9b6d68d37e4a588318a4a951d14708)。

遇到参数行为与说明不符时，可先[核对运行记录](reports/reproduction.zh-CN.md)，再按[贡献指南](CONTRIBUTING.zh-CN.md)提交修正。

---

本手册为独立参考资料。[MIT 许可证](LICENSE) · [ABC 版权声明](ABC-COPYRIGHT.txt)
