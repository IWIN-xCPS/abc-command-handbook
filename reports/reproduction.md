# Reproducibility

[简体中文](reproduction.zh-CN.md)

## Run a handbook example

With Berkeley ABC installed, start `abc -s` in the handbook root and paste the following lines at the ABC prompt. The input is [pilot.blif](../examples/pilot.blif).

```abc
read examples/pilot.blif
strash
print_stats
balance
print_stats
cec examples/pilot.blif
```

For this circuit, ABC reports `and = 20` both times and `lev` changes from 7 to 4. The final `cec` check should print `Networks are equivalent.` See the [`balance` guide](../docs/en/commands/balance.md#controlled-comparison) for help interpreting the measurements.

## Set up ABC

The recorded build used Windows x64, MSYS2 MinGW64 GCC/G++ 15.2.0, CUDD, pthread and Python 3.12, with readline disabled. Extract the [pinned source archive](https://codeload.github.com/berkeley-abc/abc/tar.gz/564d3abc8d9b6d68d37e4a588318a4a951d14708). Rename the folder containing `Makefile` to `abc` and place it next to the handbook folder. Run the shell commands below from the handbook root.

```text
workspace/
  abc/
    Makefile
    abc.rc
    i10.aig
    src/
  ABC-Handbook/
    README.md
    abc.rc
    examples/
    scripts/
```

**Windows / MinGW64.** If you need a build, first check that `gcc`, `g++` and `python` are on PATH. The builder compiles objects in a temporary directory and requires an unused output path. Skip this step if you already have the matching executable.

```sh
gcc --version
g++ --version
python --version
python scripts/build_mingw.py ../abc ../abc/abc.exe
```

**Linux / macOS.** Set up the build tools described in the [upstream instructions](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/README.md), then run `make -C ../abc ABC_USE_NO_READLINE=1`. Substitute `../abc/abc` for `../abc/abc.exe` below. Platforms, build flags and library versions can change available commands and results.

**Check the executable**

Start `..\abc\abc.exe -s` in PowerShell or `../abc/abc -s` on Linux or macOS. Enter the following at the ABC prompt. Expect an expansion beginning with `b; rw; rf;` for `alias resyn2` and ten inputs, three outputs and zero registers for `print_stats`. Use `quit` to return to the terminal.

```abc
source abc.rc
alias resyn2
read examples/pilot.blif
print_stats
quit
```

## Check the handbook

The checks below use saved records and run without ABC. Installing dependencies or downloading the browser requires network access or a local package cache.

```sh
python -m pip install -r requirements.txt
python scripts/reference.py --check
python scripts/validate.py
python scripts/preview.py site/index.html
python scripts/release.py dist/ABC-Handbook.zip
```

These checks cover identity, language parity, link structure, options, examples, diagrams and comparison tables. Add `--source ../abc` to `validate.py` to check source files and line ranges. Install Playwright for network-isolated browser checks.

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/test_site.py site/index.html
```

## Local replay

Run these commands only on reviewed scripts and inputs in a scratch copy. ABC command files can invoke external programs. Core checks print results to the terminal. The capture and experiment commands shown below save new logs under `build/`, keeping `data/evidence/` intact.

```sh
python scripts/validate.py --source ../abc
python scripts/probe_reference.py ../abc ../abc/abc.exe --output build/usage.json
python scripts/test_effects.py ../abc/abc.exe
python scripts/check_core.py --source ../abc --abc ../abc/abc.exe
python scripts/reference_runs.py ../abc ../abc/abc.exe --output build/reference.json
python scripts/experiments.py ../abc ../abc/abc.exe --out build/experiments
python scripts/teach.py ../abc ../abc/abc.exe --out build/tutorials
```

With LF line endings both copies of `abc.rc` should have SHA-256 `bbb7cc9c0c7015baa7e83b92c48f7123a4984fc89360ea95b7f4e2087f37fbde`. The help collector uses reviewed queries. On the pinned build, use `&if -?` and `&genadder -?` to request usage. In both commands `-h` triggers an operation. Captured contact addresses are masked. The `&force` citation contains U+FFFD in the upstream source. The archive substitutes a space for that character.

The option checks replay the first example and exercise truth-table ordering, SAT splitting, partitioning, BDD conversion and SOP polarity. The core runner checks outcomes and selected measurements or artifacts. Reference runs check required output, statistics, verdicts and generated files in all subdirectories against the [manifest](../data/reference/outcomes.csv). Unknown or empty selections fail. Inspect any `failed` records.

Compare `build/experiments/measurements.csv` and `build/tutorials/tutorials.csv` with the matching files in `data/evidence/`. Use metrics and verdicts because timings, random simulation and time-limited searches can vary.

## Refreshing the inventory

The historical baseline is `8710c4cbdc94d0f309f8ee3fa4f0933a8da3d589`. In its absence, `coverage.py` uses the [saved inventory](../data/legacy-inventory.json). Run the following only in a separate checkout to refresh baseline records. A new upstream revision needs a fresh identity, flag and evidence review. The historical migration baseline and [live catalog](../data/catalog.csv) serve different purposes.

```sh
python scripts/catalog.py ../abc --exe ../abc/abc.exe
python scripts/interfaces.py ../abc
python scripts/coverage.py
python scripts/sources.py ../abc --verify
python scripts/reference.py
```

## Capturing and correcting help

The probe loads a word-level design before asking `%ufar` for help. It also queries the independent `espresso` parser. Both option lists receive separate checks. In `&odc` a format mismatch prints a varying integer for verbosity, so the capture uses `omitted` and the table identifies the source default. Corrected synopses are labeled. The captured text remains available in [usage.json](../data/evidence/usage.json).
