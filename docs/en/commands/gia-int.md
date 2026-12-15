# `&int`

[简体中文](../../zh/commands/gia-int.md)

Approximate reachable states with interpolants to check one safety property. Fold separate constraints into the circuit first, then inspect status or a counterexample.

![Single safety property → Approximate reachable states → Check proof or witness](../figures/gia-int.svg)

## When to use

The example converts a circuit to an AND-inverter graph (AIG) and imports it into GIA.

Before running the example · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## Quick start

```abc
read examples/flows/safe.blif
strash
&get
&int -T 2
```

Example output

```text
IMC: Property proved.  Time =     0.01 sec
```

## How it works

A set containing the initial states and closed under successors covers every reachable state. If it excludes all bad states, it establishes the `Property proved` result shown here.

Sequential checks follow transitions from initial register states. Bounded unrolling looks for short failures. Inductive proofs must cover all later steps.

## Options

```text
&int [-TFCB <num>] [-PmbcdiprgsaeulnqzjwoxtykKvh]
```

| Flag | Effect | Reported default |
| --- | --- | --- |
| `-T <num>` | total runtime limit in seconds (0 = unlimited) | 0 |
| `-F <num>` | maximum suffix depth (0 = unlimited) | 0 |
| `-C <num>` | conflicts per image/induction/check query (0 = unlimited) | 0 |
| `-B <num>` | total live BDD node limit (0 = disabled) | 0 |
| `-P` | toggle automatic schedule (engine options/nonzero -FCB disable it) | yes |
| `-m` | toggle using MiniSat instead of CaDiCaL | no |
| `-b` | toggle backward interpolation | yes |
| `-c` | toggle independent interpolant and invariant checks | no |
| `-d` | toggle dual McMillan interpolation | no |
| `-i` | toggle induction instead of combinational containment | no |
| `-p` | toggle Pudlak interpolation for CaDiCaL | no |
| `-r` | toggle images of states outside the previous union | no |
| `-g` | toggle growing the suffix using the image depth | yes |
| `-s` | toggle bounded SAT sweeping of interpolants | no |
| `-a` | toggle selecting a small interpolant from each LRAT proof | no |
| `-e` | toggle composing and simplifying backward image queries | no |
| `-u` | toggle CaDiCaL preprocessing and search defaults | no |
| `-l` | toggle incremental CaDiCaL with LIDRUP proofs | no |
| `-n` | toggle counterexample simulation | yes |
| `-q` | toggle reset-based bounded-prefix encoding | yes |
| `-z` | toggle bounded sequential equivalence preprocessing | yes |
| `-j` | toggle bounded proof-core minimization | no |
| `-w` | toggle weakening interpolants with UNSAT cores | no |
| `-o` | toggle sharing compound state predicates | no |
| `-x` | toggle matching state predicates and Houdini induction (off = concrete states) | yes |
| `-t` | toggle forward-first tail search during the first two thirds of a timed automatic run | no |
| `-y` | toggle a short backward probe followed by forward-first search in a timed automatic run | yes |
| `-k` | toggle a timed forward probe followed by PDR2 with interpolant-derived clauses | no |
| `-K` | toggle a timed forward probe and PDR2 with repeated frame interpolation | no |
| `-v` | toggle verbose output | no |
| `-h` | print the command usage | — |

## Pitfalls

Check reset conditions, constraints and bad-output polarity. A failure can occur beyond a bounded search.

## Source and further reading

[Registration](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L144) · [`Abc_CommandAbc9Int`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2010)

Symbols in the handler · [`Imc_ManSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2014) · [`Imc_ManCheckParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2076) · [`Imc_ManPerform`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L2088)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [Glossary](../glossary.md)
