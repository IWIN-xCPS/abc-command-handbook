# `andexact`

[简体中文](../../zh/commands/andexact.md)

Synthesize a function with two-input gates, optionally restricted to ANDs with `-a`.

![Hex function 8000 → Limit to AND gates with -a → Target a∧b∧c∧d](../figures/andexact.svg)

## When to use

The three-input table `80` can cause an abnormal exit.

## Quick start

**Example syntax** · Adapt the inputs to your design.

```text
andexact -N 4 -M 3 8000
```

## How it works

A four-variable function needs a 16-bit table or four hexadecimal digits. The table `8000` is true only for four high inputs.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
andexact [-NMTSH <num>] [-Y str] [-iadmsvh] <hex>
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-N <num>` | the number of input variables | 0 |
| `-M <num>` | the number of two-input nodes | 0 |
| `-T <num>` | the runtime limit in seconds | 0 |
| `-S <num>` | the random seed for random function generation with -F &lt;num> | 0 |
| `-H <num>` | the 1-hotness algorithm used (0 = naive; 1 = seq; 2 = bim; 3 = cmd) | 1 |
| `-Y <str>` | charasteristic string of a symmetric function | unused |
| `-i` | toggle using incremental SAT (CEGAR over minterms) | no |
| `-a` | toggle using only AND-gates when K = 2 | no |
| `-d` | toggle dumping decomposed networks into BLIF files | no |
| `-s` | toggle silent computation (no messages, except when a solution is found) | no |
| `-m` | toggle minimum-node solution possibly smaller than "-M &lt;num>" | no |
| `-v` | toggle verbose printout | no |
| `-h` | print the command usage | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L75) · [`Abc_CommandAndExact`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1805)

Symbols in the handler · [`Exa9_ManExactSynthesis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1807) · [`Exa9_ManExactSynthesisIter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1808) · [`Bmc_EsParSetDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1812) · [`Abc_Base2Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcExact.c#L1918)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [Glossary](../glossary.md)
