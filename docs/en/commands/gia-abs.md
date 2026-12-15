# `&abs`

[简体中文](../../zh/commands/gia-abs.md)

Use incremental SAT to select registers to keep within a depth bound. Add `-d` to replace the current GIA with the abstraction.

![Bounded unrolling → Select registers by SAT → Install abstraction with -d](../figures/gia-abs.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&abs -F 3
```

Example output

```text
abs2 abstraction: 2/2 concrete registers; bug-free depth 3; 0.002 seconds.
```

## How it works

The example’s `2/2 concrete registers` means both state bits remain. The message `bug-free depth 3` describes only the checked horizon.

Treating internal signals as free inputs relaxes transitions. Refinement returns logic implicated by a trace to the model.

## Options

```text
&abs [-FTCSMLKAJRNDQH <num>] [-O <file>] [-prdkmjquvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-F <num>` | last BMC depth, inclusive (-1 = unlimited) | 20 |
| `-T <num>` | wall-time limit in seconds (0 = unlimited) | 60 |
| `-C <num>` | conflicts per query; limit ends the session (0 = unlimited) | 0 |
| `-S <num>` | stable depths after the depth limit | 0 |
| `-M <num>` | SAT mode (0=default, 1=focused, 2=plain, 3..8=experimental) | 2 |
| `-L <num>` | prefix cache (0=off, 1=flat, 2=shared guard) | 0 |
| `-K <num>` | truth-table cut size (0=off, 3..6 leaves) | 4 |
| `-A <num>` | inactive guards (0=free, 1=prefer false, 2=assume false) | 0 |
| `-J <num>` | depth to start compact SAT numbering (0=off) | 0 |
| `-R <num>` | simplify every num proved depths (0=off; incompatible with -M 3) | 0 |
| `-N <num>` | CBA order (0=natural, 1=reverse, 2=depth, 3=area) | 0 |
| `-D <num>` | directional CNF (0=off, 1=gates, 2=gates/flops) | 0 |
| `-Q <num>` | resolution-cut mode (0=off, 1..5=experimental) | 0 |
| `-H <num>` | assumption order (0=natural, 1=reverse, 2=old, 3=new) | 0 |
| `-O <file>` | write the abstract model as AIGER | none |
| `-p` | toggle proof-based pruning | yes |
| `-r` | toggle starting with the existing flop map | no |
| `-d` | toggle replacing the &-space AIG with the abstraction | no |
| `-k` | toggle lazy mux/AND-cut CNF encoding | yes |
| `-m` | toggle mux consensus clauses | no |
| `-j` | toggle compact SAT numbering from the start | no |
| `-q` | toggle guarded queries (disables native queries) | no |
| `-u` | toggle native queries (disables guarded queries) | yes |
| `-v` | toggle per-depth statistics | no |
| `-h` | print the command usage | — |

## Pitfalls

Replay abstract traces on the original design. If a trace is infeasible, identify the missing constraints and refine.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L98) · [`Abs2_Command`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L44)

Symbols in the handler · [`Abs2_SetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L50) · [`Gia_ManConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L110) · [`Abs2_ManCheckZeroInit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L115) · [`Abs2_ManPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L121) · [`Abs2_ManDerive`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/abs2/abs2Cmd.c#L144)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`pdr`](pdr.md) · [`read`](read.md) · [`strash`](strash.md) · [Glossary](../glossary.md)
