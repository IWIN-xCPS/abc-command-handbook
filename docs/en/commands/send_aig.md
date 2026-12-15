# `send_aig`

[简体中文](../../zh/commands/send_aig.md)

Send the current graph to the host process in bridge mode. Ordinary interactive sessions lack this channel.

![GIA by default → Bridge session channel → Graph in host process](../figures/send_aig.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read examples/pilot.blif
strash
&get
send_aig
```

## How it works

The default source is the `&` workspace. One `-a` selects the regular workspace, where a strashed network is required.

A verification status belongs to a particular design, output and solver run. Scripts can use it to choose the next action.

## Options

```text
send_aig -a
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-a` | toggle sending AIG from &-space | yes |
| `-h` | print the command usage | — |
| `-b` | **Help only**. toggle sending netlist tagged as "abstraction" | no |

## Pitfalls

Avoid stale results after loading or solving another design. Handle open, proved and refuted outcomes separately.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L76) · [`Abc_CommandSendAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L121)

Symbols in the handler · [`Gia_ManToBridgeAbsNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L156) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L172) · [`Gia_ManFromAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L173) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcIo.c#L174)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`write_cex`](write_cex.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
