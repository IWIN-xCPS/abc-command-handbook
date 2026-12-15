# `&eslim2`

[简体中文](../../zh/commands/gia-eslim2.md)

Search intensively for local replacements under a default depth bound. Nonzero iteration counts select conflict budgets.

![Depth budget → Search local replacements → Compare feasible areas](../figures/gia-eslim2.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/pilot.blif
strash
&get
&eslim2 -D 1 -I 2
```

Example output

```text
eSLIM2: budget 1800 s, seed 1
eSLIM2: nodes 20 -> 19, levels 7 -> 4, 0.049 s, 2 iterations; iteration limit.
Interrupted synthesis queries: 0; relation attempts: 0
```

## How it works

`-S` limits gates in a local replacement problem and `-R` sets the number of runs sharing the budget. Doubling `-R` leaves the overall `-T` time limit unchanged.

Exact synthesis constrains node types, connections and target functions to find an implementation within a size bound.

## Options

```text
&eslim2 [-0] [-1 <num>] [-ABCDEFGHIJLMNPQRSTUVWXYZyz <num>] [-K <seconds,...>] [-O <prefix>] [-abcdefghijklmnopqrstuvwx]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-A <num>` | AIG encoding in modes 0/1: 0 = generic, 1 = ordered pins, 2/3 = ordered pins and gates | 3 |
| `-B <num>` | base synthesis budget per size in milliseconds for modes 0/1 (0 = legacy allocation) | 5 |
| `-C <m> [n]` | bound fallback relation fanout to m levels, optionally fanin to n | unbounded |
| `-D <num>` | delay mode: 0 = area, 1 = area with depth bound, 2 = area then depth, 3 = depth | 1 |
| `-E <num>` | extra existing divisors per cut (0 to 8; respects -z) | 3 |
| `-F <num>` | local context fanin levels (0 to 64) | 24 |
| `-G <num>` | local context fanout levels (0 to 64) | 24 |
| `-H <num>` | local context gate limit (1 to 16384) | 4096 |
| `-I <num>` | the maximal iterations per run (0 = no limit) | 0 |
| `-J <num>` | AIG rewrite policy, 0 to 6 | 5 |
| `-K <seconds,...>` | strictly increasing checkpoint times, at most -T (requires -O) | — |
| `-L <num>` | protect depth gains down to this percentage of input levels in mode 1 (0 = off) | 80 |
| `-M <num>` | initial area phase, percent of budget (0 to 90) | 0 |
| `-N <num>` | random seed | 1 |
| `-O <prefix>` | save AIG checkpoints and JSON timing records without stopping the search | — |
| `-P <num>` | the probability of expanding a node | 0.50 |
| `-Q <num>` | synthesis SAT: 0..5 = CaDiCaL settings, 6 = Glucose3 | 6 |
| `-R <num>` | the number of runs of eSLIM2 + Inprocessing | 1 |
| `-S <num>` | the maximal size of considered subcircuits | 5 |
| `-T <num>` | overall time budget in seconds (fractional seconds allowed) | 1800 |
| `-U <num>` | relation SAT seconds per context (fractional allowed) | 1 |
| `-V <num>` | the verbosity level | 1 |
| `-W <m> <n>` | select up to m windows of n nodes | automatic with -Z > 1 |
| `-X <num>` | the maximal number of additional gates that may be used for depth optimization | 0 |
| `-Y <num>` | local context input limit (2 to 1024) | 256 |
| `-Z <num>` | maximum number of worker cores; 1 uses serial search | 1 |
| `-a` | toggle caching complete local relations until the graph changes | no |
| `-b` | toggle sampled witnesses for early optimality checks and relation SAT | yes |
| `-c` | toggle bias for selection of nodes on the critical path | no |
| `-d` | toggle preserving current depth for equal-area replacements in mode 1 | no |
| `-e` | toggle compact encoding of the depth bound in mode 1 | yes |
| `-f` | toggle forward expansion of root nodes | yes |
| `-g` | toggle fast gate evaluation and Gray-code traversal for sampled witnesses | yes |
| `-h` | print the command usage | — |
| `-i` | toggle in-loop rewriting and final inprocessing | yes |
| `-j` | toggle reducing replacement depth after area search in mode 1 | no |
| `-k` | toggle caching proven minimum replacements in modes 0/1 | yes |
| `-l` | toggle keeping the initial depth bound throughout mode 1 | no |
| `-m` | toggle redundant mux clauses for two-input gates | no |
| `-n` | toggle exact small enumeration (3 ANDs for up to 6 inputs; 2 ANDs for 7-10 inputs) | yes |
| `-o` | toggle skipping cuts proven optimal in area and every output arrival | yes |
| `-p` | toggle equivalent input permutations of cached replacements in mode 1 | no |
| `-q` | toggle relation SAT tuning (disable preprocessing/lucky phases) | yes |
| `-r` | toggle bounded local relations | yes |
| `-s` | toggle filling subcircuits with previously rejected gates | no |
| `-t` | toggle use taboo list | yes |
| `-u` | toggle counterexample refinement in modes 0/1 | yes |
| `-v` | toggle exhaustive relations with SAT fallback | no |
| `-w` | toggle MFFC fanin growth preserving the cut outputs | no |
| `-x` | toggle XOR gates in modes 0/2/3 (mode 1 rejects XORs) | no |
| `-y <num>` | preferred cut outputs (0 = ordinary selection; 1 to 16) | 0 |
| `-z <num>` | maximum cut inputs including divisors (2 to 16) | 10 |
| `-0` | toggle heuristic early stopping | yes |
| `-1 <num>` | evaluated cuts per root before retry/escalation | 100 |
| `-/` | Show the extended help | — |

## Pitfalls

Optimality requires excluding all smaller sizes in the same model. A timeout or a change of gate basis affects the conclusion.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L83) · [`Abc_CommandAbc9eSLIM2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2172)

Symbols in the handler · [`Es_ReadUnsigned`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2184) · [`Es2_ReadNonnegativeInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcResub.c#L2301)

[`read_truth`](read_truth.md) · [`sat`](sat.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
