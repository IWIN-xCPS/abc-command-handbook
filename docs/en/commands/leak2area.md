# `leak2area`

[简体中文](../../zh/commands/leak2area.md)

Replace library area costs with a weighted sum of original area and leakage to study leakage tradeoffs with area optimization.

![Area and leakage → Use -A 1 and -B 0.1 → New area cost · The area field now includes a leakage penalty. Applying the same command again uses 2.5 as its starting cost.](../figures/leak2area.svg)

## When to use

Before running the example · [`read_lib`](read_lib.md)

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
read_lib cells.lib
leak2area -A 1 -B 0.1
```

## How it works

For area 2 and leakage 5, these settings rewrite area as 2 + 0.1 × 5 = 2.5. Repeating the command uses the updated value, so reload the original library before changing weights.

A cell library associates Boolean functions with gates, areas and timing models. Available functions and input polarity affect feasible matches.

## Options

```text
leak2area [-AB float] [-v]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A float` | the multiplicative coefficient to transform area | 1.00 |
| `-B float` | the multiplicative coefficient to transform leakage | 1.00 |
| `-v` | **No effect.** Does not change the level of detail in the output. | — |
| `-h` | print the help massage | — |

## Pitfalls

Check the library format and drive conditions. Area and delay are comparable only under a consistent model.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L108) · [`Scl_CommandLeak2Area`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L503)

Symbols in the handler · [`Abc_SclConvertLeakageIntoArea`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L549)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [Glossary](../glossary.md)
