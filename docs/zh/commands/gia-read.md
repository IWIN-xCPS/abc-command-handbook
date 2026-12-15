# `&read`

[English](../../en/commands/gia-read.md)

从文件直接读取与反图到 GIA 工作区，默认使用 AIGER 格式。

![文件 copy.aig → 将 AIGER 读入 GIA → 用 &ps 核对端口 · 往返读写 pilot.blif 保留了 10 个输入、3 个输出。MiniAIG 文件即使以 .aig 结尾也要加 -m。](../figures/gia-read.svg)

## 何时用

已有 AIGER 文件且接下来只用 `&` 命令时直接读取。普通 BLIF 先用 [`read`](read.md)，再用 [`&get`](gia-get.md)。下例用 [`&write`](gia-write.md) 生成输入文件，建议在空目录副本中运行以免覆盖同名文件。

## 快速上手

```abc
read examples/pilot.blif
strash
&get -n
&write copy.aig
&read copy.aig
&ps -x
```

`&ps` 显示读回的 `copy` 有 10 个输入、3 个输出、20 个与节点，深度为 7。

```abc
read examples/pilot.blif
strash
&get -n
&write -m tiny.aig
&read -m tiny.aig
&ps -x
```

这里也用 `.aig` 后缀，但文件实际是 MiniAIG，读写都指定 `-m`。`tiny` 的规模与上例相同。

## 工作原理

默认读取器解码 AIGER 的输入、寄存器、输出及与节点。结构哈希会复用输入和极性都相同的与节点。`-x` 跳过这一步，让连续三个与节点组成的异或模式先保持原样，再把符合条件的私有结构恢复成原生异或。成功后 ABC 用新图替换 GIA，普通当前网络仍独立存在。

## 参数

`&read [-csxmnlpvh] file`

### 常用参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-s` | 开 | 切换结构哈希。指定一次时跳过。 |
| `-x` | 关 | 从 AIGER 恢复连续的私有三与门异或模式。 |
| `-m` | 关 | 读取 MiniAIG。 |
| `-l` | 关 | 读取 MiniLUT。 |
| `-h` | — | 显示用法，其中命令写作 `&r`。 |

### 进阶参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-c` | 关 | 在 AIGER 或 MiniAIG 分支请求简单图。 |
| `-n` | 关 | 把 MiniAIG 作为一组超级门导入。 |
| `-p` | 关 | 帮助未列出的简化 Verilog 解析器，此路径用 `-c` 请求名称。 |
| `-v` | 关 | 传给 `-n` 的详细输出选项。 |

## 易错点

- 只提供一个文件名。格式选项同时出现时依次优先选择 `-p`、`-m`、`-n`、`-l`，最后才是 AIGER。
- `-p` 只支持特定的简化语法，解析失败后源码仍会访问返回的图。常规设计优先选用对应的正式读取器。
- 读回后比较节点数只能检查规模。要确认功能请做等价性检查。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L92) · [`Abc_CommandAbc9Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L474-L589)
- [`Gia_AigerRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaAiger.c#L1377-L1380) 进入 AIGER 读取器。
- [`Gia_ManCreateXors`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMuxes.c#L194-L232) 识别异或模式。
- [`Gia_ManReadMiniAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMini.c#L220-L230) 导入 MiniAIG。
- [`Gia_FileSimpleRead`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/acb/acbFunc.c#L555-L565) 执行简化词法分析和解析。

[AIGER 格式说明](https://fmv.jku.at/aiger/FORMAT) 解释文件头、文字编码和二进制与门记录。
