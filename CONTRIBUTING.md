# Contributing

[简体中文](CONTRIBUTING.zh-CN.md)

Start with [catalog.csv](data/catalog.csv). Check the registration, build guards and workspace. Keep prefixes intact. A shortcut or preset links to its canonical command.

## Where to edit

Use the `id` in [`catalog.csv`](data/catalog.csv) for filenames. Core entries have `batch = 0`. All other guides are generated. Edit their data sources and regenerate, since a later build can overwrite changes made directly to generated pages.

| Type | Source |
| --- | --- |
| Core guides | `docs/{zh,en}/commands/<id>.md` |
| Reference guides | `data/reference/*.tsv`, `data/reference/notes-*.txt` |
| Topics and options | `data/reference/topics.txt`, `data/reference/options-*.json`, `data/reference/extra-options.txt` |
| Specialized parsers | `data/reference/frontend-options.txt` |
| Guides, indexes and corrected synopses | `scripts/reference.py` |
| Option behavior | `data/reference/option-effects.csv`, `scripts/option_effects.py` |
| Expected results | `data/reference/outcomes.csv`, `scripts/reference_runs.py` |
| Illustrations and comparisons | `scripts/illustrations.py`, `scripts/comparisons.py`, `scripts/tutorial_pages.py` |
| Paths, glossary and experiment notes | `docs/{zh,en}/paths.md`, `glossary.md`, `experiments.md` |
| Homepage and reader | `scripts/home.js`, `scripts/home.css`, `scripts/view.html`, `scripts/depth.*`, `scripts/tutorial.*` |
| Offline and multi-page builds | `scripts/preview.py`, `scripts/website.py` |
| Browser checks | `scripts/test_site.py`, `scripts/test_website.py` |

Each command row in the reference TSVs stores name, topic, recipe, Chinese lead and English lead. Prefix a conditional recipe with `!` or use `-` for a restricted entry. Other recipes need a matching record. The notes files use tilde-separated name, Chinese and English fields. Regenerate reference pages with `python scripts/reference.py`.

### Update a diagram

Each row in `data/visual-*.tsv` has six tab-separated fields for the command ID, diagram type, English steps, Chinese steps and the two captions in the same order. Separate three steps with `|`. Use `-` for empty captions. For a text-only entry, set the type to `skip`, leave both step fields empty and explain the omission in both languages.

For a three-step diagram, choose drawings from `scripts/sketches*.py` or `scripts/examples_*.py` in `data/diagram-art.tsv`. Paired examples live in `data/diagram-cases.tsv`. See `scripts/lessons.py` for side-by-side comparisons and `scripts/sketches_cases.py` for the other paired drawings. Keep the timelines in `scripts/timelines.py` in sync with the alias order in `abc.rc`. Run `python scripts/test_diagrams.py` to check the examples and script order.

Run `python scripts/diagrams.py --write` to refresh the SVGs and Markdown in both languages. Review the wide, narrow and dark layouts. Check any measured values against the corresponding output.

The 11 interactive experiments have separate figures and comparison tables. After reviewing the evidence, refresh the relevant set with `python scripts/illustrations.py` and `python scripts/comparisons.py --write`, or with `python scripts/tutorial_pages.py`. For learning paths, replay each section in a fresh session and compare the code, input paths and results between languages.

Trace a flag to the operation that consumes it. Record unused settings, shared state and unreachable branches separately. Use a control case that can distinguish the two behaviors. Review the expected output, statistics, verdicts and file paths independently before accepting a new capture.

## Editorial standard

1. Begin with the decision a reader needs to make. Use When to use, Quick start, How it works, Options, Pitfalls and Source and further reading. Match code, flags, links and results across languages.
2. Grade A adds illustrated comparisons and trade-offs. B explains mechanism, inputs and interpretation. C focuses on lookup, fields and side effects. Evidence status is independent.
3. Prefer minimal, fresh-session examples. Cross-check help, parser, branches and backend. Identify defaults, toggles, positional arguments, side effects and workspace.
4. Separate SAT, UNSAT, undecided, no-op and crash outcomes. Record inputs, version, outputs and checks. Mark external dependencies, untested flags and inferences.
5. Only submit redistributable material. Remove private designs, machine paths and contact data. Preserve provenance and required notices.

## Checks

```sh
python -m pip install -r requirements.txt
python scripts/reference.py --check
python scripts/validate.py
python scripts/preview.py site/index.html
python scripts/release.py dist/ABC-Handbook.zip
```

The first two commands below install Playwright and Chromium for browser checks. If both are already installed, run just the third. Follow the [reproduction guide](reports/reproduction.md) before replaying trusted examples locally. CI does not execute submitted ABC commands.

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/test_site.py site/index.html
```

## Website preview and deployment

Build the site from the repository root into a new or empty directory. Open `build/web/index.html` to preview it. The browser test starts a temporary loopback server to check project subpaths, command URLs, search and the offline download.

```sh
python scripts/website.py build/web
python scripts/test_website.py build/web
```

Deployment requires a public repository. For the first launch, choose GitHub Actions as the Pages source, set the repository variable `HANDBOOK_PAGES` to `enabled` and run **Publish handbook** on `main`. Future pushes to `main` deploy the tested site after checks pass. Use the returned URL for the README and repository homepage. Removing the variable stops future deployments. To take a live site down, unpublish it in Pages settings.
