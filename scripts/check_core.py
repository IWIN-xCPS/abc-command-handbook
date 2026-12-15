"""Check both translations and the recorded runs of all core examples.

With --abc PATH --source DIR, also replay each example in a fresh directory.
Only use a trusted ABC binary and source tree. No build is required offline.
"""

import argparse
import itertools
import json
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from catalog import ROOT, invoke, slug
from sources import CORE
from test_pilot import FENCE

NAMES = {slug(command): command for command in CORE}
ALLOWED = set(CORE) | {
    'addbuffs', 'alias', 'print_gates', 'print_status', 'r2rs', 'write_cex',
}
ERROR = re.compile(
    r'^\s*(?:usage:|error:|unknown (?:command|option)|assertion failed|aborted'
    r'|cannot open|.*has failed\.|.*requires a|.*only works|.*works only)',
    re.I | re.M,
)
# Fixed-size fixtures make structural counts reproducible with the pinned ABC.
# Ignore wall time, memory, averages and solver progress.
STAT = re.compile(
    r'\b(i/o|pi|po|lat|and|choice|nd|edge|cube|aig|bdd|lev|ch|lut|area|delay)'
    r'\s*=\s*(\d+(?:\.\d+)?(?:\s*/\s*\d+)?)'
)
FAILED_CEC = {('cec', 2), ('dsec', 2), ('gia-cec', 2)}
STATUS = {
    'sat': (0, 1), 'prove': (None, 1), 'pdr': (1, 0), 'bmc': (-1, 0),
}
# Properties that are meaningful even without replaying the stored transcript.
KEY_LINES = {
    ('pdr', 1): r'Property proved\.',
    ('read_aiger', 2): r'Property proved\.',
    ('bmc', 1): r'Solved 1 outputs of frame 0\..*Solved 1 outputs of frame 1\.',
    ('bmc', 2): r'Output 0 .* was asserted in frame 2\.',
    ('pdr', 2): r'Output 0 .* was asserted in frame 2\.',
    ('gia-cec', 2): r'Disproved at least one output .*zero-based number 0',
    ('gia-get', 2): r'\bch = 6\b',
    ('gia-put', 1): r'Primary outputs \(3\): 0=match 1=mux 2=parity',
    ('gia-ps', 2): r'LUT = 7 .*3=4 .*4=3 ',
    ('map', 1): r'TOTAL Instance = 13 Area = 20\.00\b',
    ('map', 2): r'TOTAL Instance = 14 Area = 20\.00\b',
    ('print_io', 1): r'Primary inputs \(10\): .*Primary outputs \(3\): .*Latches \(0\):',
    ('print_io', 2): r'Node ab Fanins \(2\): a b Fanouts \(2\): abc x y',
    ('print_level', 1): r'Level = 4\. COs = 1\..*Level = 5\. COs = 1\..*Level = 7\. COs = 1\.',
    ('print_level', 2): r'Outputs by level: 0=7 1=5 2=4',
    ('sweep', 1): r'Sweep removed 33 nodes\.',
    ('sweep', 2): r'Removed 39 single input nodes\.',
    ('cleanup', 1): r'Cleanup removed 0 dangling nodes\.',
    ('cleanup', 2): r'0=match 1=mux 2=parity.*0=pi0 .*0=po0 1=po1 2=po2',
    ('drw', 2): r'DAR_RESUB cut=6 roots=72 commits=16 gain=16\b',
    ('drf', 1): r'Extended = 0\. Used = 8\.',
    ('drf', 2): r'Extended = 11\. Used = 8\.',
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def command_lines(row):
    commands = row['code'].splitlines()
    if row['appended']:
        extra = row['appended'].split('; ')
        require(all(line.split()[0] in {'&put', 'strash', 'cec'} for line in extra if line),
                'unexpected verification command')
        commands.extend(extra)
    for line in commands:
        # Only reviewed ABC commands and local files. Never execute a shell
        # escape, additional source command or alias definition from Markdown.
        require(re.fullmatch(r'[A-Za-z0-9./ &_-]+', line) and '..' not in line,
                f'unexpected syntax in {line!r}')
        name, *args = line.split()
        require(name in ALLOWED, f'unreviewed command {name!r}')
        require(all(not arg.startswith('/') and
                    ('/' not in arg or arg.startswith('examples/')) for arg in args),
                f'unexpected path in {line!r}')
        if name == 'alias':
            require(len(args) == 1 and args[0] in ALLOWED, f'unexpected alias query {line!r}')
        for arg in args:
            if arg.startswith('examples/'):
                require((ROOT / arg).is_file(), f'missing input {arg}')
    return commands


def check_output(key, commands, output):
    """Check verdicts independently, and extract the sequence of stable stats."""
    name, index = key
    fail = ERROR.search(output)
    require(not fail, f'unexpected diagnostic {fail.group(0)!r}' if fail else '')
    flat = ' '.join(output.split())
    stats = []
    for line in output.splitlines():
        if re.search(r'\blev\s*=', line) and re.search(r'\b(?:i/o|lut|pi)\s*=', line):
            stats.append(tuple((k, v.replace(' ', '')) for k, v in STAT.findall(line)))

    ops = {line.split()[0] for line in commands}
    if ops & {'cec', '&cec', 'dsec'}:
        verdict = 'NOT EQUIVALENT' if key in FAILED_CEC else 'equivalent'
        actual = re.findall(r'^Networks are (NOT EQUIVALENT|equivalent)\b', output, re.M)
        require(actual == [verdict], f'expected {verdict}, got {actual}')
    elif ops & {'sat', 'prove'}:
        positive = name in {'sat', 'prove', 'miter', 'write_cnf'} and index == 1
        verdict = 'SATISFIABLE' if positive else 'UNSATISFIABLE'
        actual = re.findall(r'^(UNSATISFIABLE|SATISFIABLE)\b', output, re.M)
        require(actual == [verdict], f'expected {verdict}, got {actual}')
    elif not stats:
        require(key in KEY_LINES, 'missing structural measurements or verdict')

    if 'print_status' in ops:
        status = STATUS[name][index - 1]
        require(re.findall(r'^Status\s*=\s*(-?\d+)\b', output, re.M) == [str(status)],
                f'expected proof status {status}')
    if name == 'read_genlib':
        require('Entered genlib library with 11 gates' in flat, 'expected 11 library gates')
    if name == 'dc2':
        require(flat.count('Balance:') == (1 if index == 1 else 3), 'wrong balance pass count')
    if key in KEY_LINES:
        require(re.search(KEY_LINES[key], flat), f'missing result /{KEY_LINES[key]}/')
    return stats


def load_cases():
    evidence = ROOT / 'data/evidence'
    expected = {(name, i) for name in NAMES for i in (1, 2)}
    cases = {}
    for path in [evidence / 'pilot.json', *sorted(evidence.glob('core-*.json'))]:
        for row in json.loads(path.read_text(encoding='utf8')):
            key = (row['id'], row['example'])
            require(key in expected and key not in cases, f'{path.name}: unexpected or repeated {key}')
            require(all(isinstance(row.get(k), str) for k in ('code', 'appended', 'verdict', 'output'))
                    and row['verdict'].strip(), f'{path.name}: incomplete evidence for {key}')
            cases[key] = row
    require(set(cases) == expected, f'missing examples {sorted(expected - set(cases))}')
    for name, command in NAMES.items():
        blocks = [cases[name, i]['code'] for i in (1, 2)]
        for lang in ('zh', 'en'):
            page = ROOT / f'docs/{lang}/commands/{name}.md'
            md = page.read_text(encoding='utf8')
            require(md.startswith(f'# \x60{command}\x60\n'), f'wrong heading in {page}')
            require(FENCE.findall(md) == blocks, f'example differs from evidence in {page}')
    for key, row in cases.items():
        try:
            commands = command_lines(row)
            query = 'source abc.rc; ' + '; '.join(commands)
            require(f'ABC command line "{query}"' in row['output'].splitlines()[0],
                    'recorded command line differs from example and appended verification')
            stats = check_output(key, commands, row['output'])
            yield key, commands, query, stats
        except (ValueError, IndexError) as error:
            raise ValueError(f'{key} in evidence: {error}') from error


def check_cnf(path, index):
    """Independently evaluate the two five-variable DIMACS fixtures."""
    lines = [line.split() for line in path.read_text(encoding='ascii').splitlines()
             if line.strip() and not line.lstrip().startswith('c')]
    count = 5 if index == 1 else 7
    require(lines and lines[0] == ['p', 'cnf', '5', str(count)], 'unexpected CNF header')
    clauses, clause = [], []
    for token in itertools.chain.from_iterable(lines[1:]):
        lit = int(token)
        require(abs(lit) <= 5, 'out-of-range DIMACS variable')
        if lit:
            clause.append(lit)
        else:
            clauses.append(clause)
            clause = []
    require(not clause and len(clauses) == count, 'incorrect DIMACS clause count')
    satisfiable = any(
        all(any(bits[abs(lit) - 1] == (lit > 0) for lit in c) for c in clauses)
        for bits in itertools.product((False, True), repeat=5)
    )
    require(satisfiable == (index == 1), 'DIMACS result disagrees with the SAT example')


def check_files(key, commands, wd):
    for line in commands:
        if line.startswith(('write_', '&write ')):
            path = wd / line.split()[-1]
            require(path.is_file() and path.stat().st_size, f'empty or missing {path.name}')
            if line.startswith('write_cnf '):
                check_cnf(path, key[1])

    if key == ('sat', 1):
        require((wd / 'sat.txt').read_text().strip() == '11', 'expected AND witness 11')
    if key == ('pdr', 1):
        proof = (wd / 'proof.pla').read_text().splitlines()
        require({'.i 2', '.o 1', '.p 1', '.ilb q r', '11 1', '.e'} <= set(proof),
                'the invariant must exclude q=r=1')
    if key == ('write_verilog', 2):
        text = (wd / 'lut.v').read_text()
        require(len(re.findall(r'^\s*lut4\s*#', text, re.M)) == 7, 'expected seven lut4 instances')
    if key == ('gia-write', 2):
        text = (wd / 'demo.v').read_text()
        require(re.search(r'\bmodule\s+pilot\b', text) and re.search(r'\bassign\s+', text),
                'expected pilot module and continuous assignments')


def replay(case, exe, source):
    key, commands, query, expected = case
    try:
        with tempfile.TemporaryDirectory() as tmp:
            wd = Path(tmp)
            shutil.copyfile(source / 'abc.rc', wd / 'abc.rc')
            shutil.copytree(ROOT / 'examples', wd / 'examples')
            output = re.sub(r'\x1b\[[0-9;]*m', '', invoke(exe, wd, query))
            actual = check_output(key, commands, output)
            require(actual == expected, f'statistics changed\nexpected {expected}\nobserved {actual}')
            check_files(key, commands, wd)
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as error:
        raise RuntimeError(f'{key} during replay: {error}') from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--abc', type=Path, help='ABC executable for replay')
    parser.add_argument('--source', type=Path, help='ABC source tree containing abc.rc')
    args = parser.parse_args()
    if bool(args.abc) != bool(args.source):
        parser.error('supply both --abc and --source for replay, or neither for offline checks')

    cases = list(load_cases())
    print(f'Checked {len(NAMES)} bilingual core manuals against {len(cases)} recorded examples.')
    if args.abc:
        exe, source = args.abc.resolve(), args.source.resolve()
        if not exe.is_file() or not (source / 'abc.rc').is_file():
            parser.error('expected an ABC executable and a source tree containing abc.rc')
        with ThreadPoolExecutor(max_workers=3) as pool:
            for result in pool.map(lambda case: replay(case, exe, source), cases):
                pass
        print(f'Replayed {len(cases)} examples. Verdicts, measurements and generated files passed.')


if __name__ == '__main__':
    main()
