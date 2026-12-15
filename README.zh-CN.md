# ABC 命令手册

**[命令索引](docs/zh/index.md)** · [学习路线](docs/zh/paths.md) · [对照实验](docs/zh/experiments.md) · [术语表](docs/zh/glossary.md) · [English](README.md)

用 [Berkeley ABC](https://github.com/berkeley-abc/abc) 做逻辑综合与形式验证时，可以在这里查命令、看电路发生了什么变化，并学会验证结果。

**827 个命令条目** · **644 个实测示例** · **169 组对照实验**

## 不增加逻辑门，能缩短最长路径吗？

在 [`pilot.blif`](examples/pilot.blif) 上，[`balance`](docs/zh/commands/balance.md) 将最长路径从 **7 层降到 4 层**，AND 节点数保持在 20 个。加上 `-d` 允许复制节点后，多用了一个 AND 节点，路径没有进一步缩短。

![同一电路经 strash 后有 7 层、20 个 AND 节点。balance 得到 4 层、20 个 AND 节点。balance -d 得到 4 层、21 个与节点。](docs/assets/pilot-zh.svg)

### 在 ABC 中试一试

[准备好 ABC](reports/reproduction.zh-CN.md) 后，在包含 `examples/` 的目录启动 `abc -s`。看到 ABC 提示符后，粘贴这六行命令。

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
cec examples/pilot.blif
```

比较两次 [`print_stats`](docs/zh/commands/print_stats.md) 输出中的 `and` 和 `lev`。最后的 [`cec`](docs/zh/commands/cec.md) 应显示 `Networks are equivalent.`，说明新旧电路在所有输入下的输出都相同。

要复现图中第三行，请重新开始，把 `balance` 换成 `balance -d`。也可以查看[五个电路的对照结果](docs/zh/commands/balance.md#对照实验)。

## 按任务找命令

| 想做什么 | 从这些命令开始 |
| --- | --- |
| 读入电路并检查逻辑结构 | [`read`](docs/zh/commands/read.md) · [`strash`](docs/zh/commands/strash.md) · [`print_stats`](docs/zh/commands/print_stats.md) |
| 减少逻辑门或缩短路径 | [`rewrite`](docs/zh/commands/rewrite.md) · [`balance`](docs/zh/commands/balance.md) · [`resyn2`](docs/zh/commands/resyn2.md) |
| 在普通网络和 GIA 工作区之间传递电路 | [`&get`](docs/zh/commands/gia-get.md) · [`&ps`](docs/zh/commands/gia-ps.md) · [`&put`](docs/zh/commands/gia-put.md) |
| 将逻辑映射到 FPGA 查找表 | [`if`](docs/zh/commands/if.md) · [`&if`](docs/zh/commands/gia-if.md) |
| 验证等价性或寻找反例 | [`cec`](docs/zh/commands/cec.md) · [`sat`](docs/zh/commands/sat.md) · [`pdr`](docs/zh/commands/pdr.md) |

**读脚本时留意前缀。** `if` 映射普通工作区的网络，`&if` 映射 GIA 图。`&if -h` 会执行映射，想查帮助时可以直接阅读[参数表](docs/zh/commands/gia-if.md#参数)。

## 离线阅读

如果拿到的是独立网页或 `ABC-Handbook.zip` 发行包，直接打开 `ABC-Handbook.html`。首次打开默认显示英文，点 **中文** 即可切换。试着搜索 `rw -z`、`&if -K 4` 或“反例”。在“运行示例”中可下载配套电路。

克隆仓库或下载 GitHub 源码后，可以直接阅读 [Markdown 手册](docs/zh/index.md)。若要生成带搜索功能的离线网页，在仓库根目录用 Python 3.12 运行以下命令。

```sh
python -m pip install -r requirements.txt
python scripts/preview.py site/index.html
```

用浏览器打开 `site/index.html` 即可阅读，无需安装 ABC 或启动服务器。

## 覆盖范围与贡献

[查看命令目录](data/catalog.csv)或[了解统计口径](reports/coverage.zh-CN.md)。827 个条目中，594 个配有实测示例，215 个需要额外输入或准备，18 个仅作说明。手册对应 [ABC 564d3abc](https://github.com/berkeley-abc/abc/tree/564d3abc8d9b6d68d37e4a588318a4a951d14708)。

遇到参数行为与说明不符时，可先[核对运行记录](reports/reproduction.zh-CN.md)，再按[贡献指南](CONTRIBUTING.zh-CN.md)提交修正。

---

本手册为独立参考资料。[MIT 许可证](LICENSE) · [ABC 版权声明](ABC-COPYRIGHT.txt)
