# `@map_dsp`

[简体中文](../../zh/commands/sn-map_dsp.md)

Map eligible multiplications to UltraScale+ DSP primitives to see which operations can use dedicated arithmetic resources.

![Multipliers → Check DSP eligibility → UltraScale+ DSP blocks](../figures/sn-map_dsp.svg)

## When to use

Before running the example · [`@read`](sn-read.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
@read design.sn
@map_dsp -v
```

## How it works

The target DSP48E2 has multiplier input widths of 27 and 18 bits. A wide multiplication can split into partial products, so `DSP instances` counts hardware instances.

An HDL frontend resolves modules, instances and parameters for a selected top level. Instance paths distinguish copies of the same module.

## Options

```text
@map_dsp [-vh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-v` | print mapping statistics | — |
| `-h` | print the command usage | — |

## Pitfalls

Check top level, defines and source order. Frontend support depends on build settings and installed dependencies.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1131) · [`Sn_CommandMapDsp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1758)

Symbols in the handler · [`Sn_CommandCheckDesign`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1771) · [`Sn_CommandMapTech`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/sn/snCom.c#L1773)

[`@read`](sn-read.md) · [`@blast`](sn-blast.md) · [`&ps`](gia-ps.md) · [Glossary](../glossary.md)
