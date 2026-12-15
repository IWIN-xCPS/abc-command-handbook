"""Refresh bilingual tutorial figures and comparisons from teach.py evidence."""
import argparse
import json
import re
import sys
from xml.etree import ElementTree

if __name__ == "__main__":
    sys.dont_write_bytecode = True

from catalog import PIN, ROOT
from illustrations import BLUE, FAINT, GREY, INK, MINT, ROSE, SKY, TEAL, Figure
from teach import flows, queries


DESIGNS = ("pilot", "shared", "adder8", "mux16", "i10")
LANGUAGES = ("zh", "en")
ALT = {
    "balance": ("四输入与的三层串联和两层平衡树", "Four inputs, three ANDs, three levels in a chain or two in a tree"),
    "if": ("adder8 在不同 LUT 宽度和面积目标下的节点数和层数", "Node counts and levels on adder8 across LUT widths and objectives"),
    "dch": ("在 mux16 上保留结构选择，四输入 LUT 映射少一层", "Choices save one level on mux16 with four-input LUTs"),
    "map": ("用教学库比较两个串联的 AND2 与一个 AND3", "Two cascaded AND2 cells versus one AND3 in the teaching library"),
    "sat": ("与门和或门的两个差异输入都不违反单向蕴含", "AND and OR differ on two inputs, yet AND always implies OR"),
    "pdr": ("连续两拍输入 1，流水线到达坏状态 11，互锁电路停在 10", "Two high inputs take the pipeline to bad state 11 while the interlock stays at 10"),
}


def graph(lang, name, height):
    return Figure(lang, *ALT[name], height)


def balance_graph(lang):
    f = graph(lang, "balance", 238)
    f.line("M320 20V220", FAINT)
    for x, title, color in [
        (0, f.t("串联 · 3 层", "Chain · 3 levels"), BLUE),
        (320, f.t("平衡 · 2 层", "Tree · 2 levels"), TEAL),
    ]:
        f.text(x + 160, 27, title, color, 18, 700)
        for i, name in enumerate("abcd"):
            f.text(x + 46 + i * 76, 55, name, INK, 16)
    # Lay out by gate level. All four pins arrive at level zero.
    f.line("M46 62V73H74V82 M122 62V73H94V82 M84 112V121H137V130 "
           "M198 62V121H157V130 M147 160V169H193V178 M274 62V169H213V178")
    for x, y in ((84, 97), (147, 145), (203, 193)):
        f.box(x, y, 58, 30, "∧", BLUE, SKY, 19)
    f.line("M366 62V73H394V82 M442 62V73H414V82 M518 62V73H546V82 "
           "M594 62V73H566V82 M404 112V121H470V130 M556 112V121H490V130")
    for x, y in ((404, 97), (556, 97), (480, 145)):
        f.box(x, y, 58, 30, "∧", TEAL, MINT, 19)
    f.line("M203 208V221", BLUE)
    f.line("M480 160V173", TEAL)
    f.dot(203, 221, BLUE, 3)
    f.dot(480, 173, TEAL, 3)
    f.text(480, 211, f.t("两种接法都用 3 个与门", "Both use 3 AND gates"), GREY, 16)
    return f.done()


def lut_graph(lang, runs):
    f = graph(lang, "if", 231)
    f.text(24, 28, "adder8", INK, 19, 700, "start")
    cases = ("lut3", "lut4", "area", "lut6")
    for i, case in enumerate(cases):
        f.text(24, 70 + 44 * i, flows[case], INK, 16, 600, "start")
    for x, key, label, color, bg in [
        (133, "nd", f.t("逻辑节点数", "Logic nodes"), BLUE, SKY),
        (394, "lev", f.t("逻辑层数", "Levels"), TEAL, MINT),
    ]:
        values = [runs["adder8", case]["stats"][-1][key] for case in cases]
        f.text(x, 28, label, color, 17, 700, "start")
        for i, value in enumerate(values):
            y = 64 + 44 * i
            width = round(175 * value / max(values))
            f.add(f'<rect x="{x}" y="{y-11}" width="175" height="22" rx="5" fill="{bg}"/>')
            f.add(f'<rect x="{x}" y="{y-11}" width="{width}" height="22" rx="5" fill="{color}"/>')
            f.text(x + 208, y + 6, value, color, 18, 700)
    return f.done()


def choices_graph(lang, runs):
    f = graph(lang, "dch", 215)
    initial = runs["mux16", "strash"]["stats"][0]["and"]
    choices = runs["mux16", "dch4"]["stats"][0]
    f.text(25, 35, "mux16", INK, 18, 700, "start")
    f.text(600, 30, f.t("映射结果", "Mapped cover"), GREY, 15, 600, "end")
    f.box(79, 116, 114, 48, f"{initial} AND", INK)
    f.line("M136 116H160V66H347 M338 61L347 66L338 71", BLUE)
    f.line("M160 116V167H347 M338 162L347 167L338 172", TEAL)
    f.box(248, 167, 156, 40, f.t(f"{choices['choice']} 个选择", f"{choices['choice']} choices"), TEAL, MINT, 16)
    f.text(247, 136, "dch", TEAL, 17, 700)
    for case, y, color, bg in (("lut4", 66, BLUE, SKY), ("dch4", 167, TEAL, MINT)):
        result = runs["mux16", case]["stats"][-1]
        f.box(398, y, 96, 40, "if -K 4", color)
        f.line(f"M446 {y}H471 m-8 -5l8 5l-8 5", color)
        f.text(547, y - 4, f.t(f"{result['nd']} 个 LUT", f"{result['nd']} LUTs"), color, 18, 700)
        f.text(547, y + 18, f.t(f"{result['lev']} 层", f"{result['lev']} levels"), INK, 16, 600)
    return f.done()


def cell_graph(lang):
    f = graph(lang, "map", 231)
    # The teaching library has equal rise/fall block delays and zero load coefficients.
    f.text(28, 29, f.t("三输入与 · 同时到达", "Three-input AND · equal arrivals"), INK, 17, 700, "start")
    f.text(444, 29, f.t("面积", "Area"), BLUE, 17, 700)
    f.text(557, 29, f.t("延迟", "Delay"), TEAL, 17, 700)
    f.line("M24 130H616 M374 16V213", FAINT, 1.5)
    f.line("M49 61H99 M49 81H99 M190 71H243 M49 109H218V91H243 M334 81H358")
    f.line("M49 154H243 M49 174H243 M49 194H243 M334 174H358")
    for y, name in [(61, "a"), (81, "b"), (109, "c"), (154, "a"), (174, "b"), (194, "c")]:
        f.text(32, y + 5, name, INK, 16)
    for x, y in ((145, 71), (289, 81)):
        f.box(x, y, 91, 42, "AND2", BLUE, SKY)
    f.box(289, 174, 91, 62, "AND3", TEAL, MINT)
    for x, expr, upper, lower, color in [(444, "1.5 + 1.5", "3.00", "2.00", BLUE),
                                          (557, "1.0 + 1.0", "2.00", "1.30", TEAL)]:
        f.text(x, 70, expr, GREY, 15)
        f.text(x, 99, upper, color, 21, 700)
        f.text(x, 181, lower, color, 21, 700)
    return f.done()


def sat_graph(lang, runs):
    f = graph(lang, "sat", 239)
    for x, label in [(54, "a b"), (153, "A = a ∧ b"), (265, "B = a ∨ b"), (409, "A ⊕ B"), (550, "A ∧ ¬B")]:
        f.text(x, 29, label, INK, 17, 700)
    f.line("M22 41H618 M330 13V221", FAINT, 1.5)
    for i in range(4):
        a, b = divmod(i, 2)
        left, right = a & b, a | b
        y = 62 + 34 * i
        for x, val in [(54, f"{a} {b}"), (153, left), (265, right)]:
            f.text(x, y + 6, val, INK, 17)
        for x, val in [(409, left ^ right), (550, left & (1 - right))]:
            if val:
                f.box(x, y, 58, 26, val, BLUE, SKY, 17)
            else:
                f.text(x, y + 6, val, GREY, 17)
    for x, case in [(409, "different"), (550, "identical")]:
        status = runs["sat", case]["stats"][0]["status"]
        f.text(x, 214, "SAT" if status == 0 else "UNSAT", BLUE if status == 0 else TEAL, 18, 700)
    f.text(24, 214, f.t("有一行输出 1 即可满足", "One row with 1 is enough for SAT"), GREY, 15, 550, "start")
    return f.done()


def pdr_graph(lang):
    f = graph(lang, "pdr", 230)
    f.text(22, 30, f.t("状态 qr", "State qr"), INK, 17, 700, "start")
    for i in range(3):
        f.text(169 + i * 151, 30, f.t(f"第 {i} 帧", f"Frame {i}"), GREY, 16)
    for y, design, states in [(78, "safe.blif", ("00", "10", "10")), (160, "bug.blif", ("00", "10", "11"))]:
        f.text(22, y + 6, design, INK, 17, 600, "start")
        for i, state in enumerate(states):
            x = 169 + 151 * i
            if i:
                f.line(f"M{x-117} {y}h80 m-8 -5l8 5l-8 5")
                f.text(x - 76, y - 10, "en = 1", GREY, 14)
            color = BLUE if i < 2 else ROSE if state == "11" else TEAL
            bg = SKY if i < 2 else "#ffebe4" if state == "11" else MINT
            f.box(x, y, 67, 44, state, color, bg, 20)
        f.text(570, y + 6, "bad = " + str(int(state == "11")), color, 17, 650)
    f.text(320, 213, f.t("相同输入序列 · 坏输出 bad = q ∧ r", "Same inputs in both traces · bad = q ∧ r"), GREY, 16)
    return f.done()


def assets(data):
    """Return the same language / command / state structure as illustrations.assets."""
    index = {(r["design"], r["case"]): r for r in data["runs"]}
    return {lang: {
        "balance": {0: balance_graph(lang)}, "if": {0: lut_graph(lang, index)},
        "dch": {0: choices_graph(lang, index)}, "map": {0: cell_graph(lang)},
        "sat": {0: sat_graph(lang, index)}, "pdr": {0: pdr_graph(lang)}
    } for lang in LANGUAGES}

# All scripts in the evidence were run in isolated directories with flat filenames.
# Examples in the handbook use paths relative to the repository root instead.
def replay(run):
    folders = {"pilot": "", "teaching": "mapping/", "adder8": "lab/", "mux16": "lab/", "shared": "lab/"}
    if run["design"] == "i10":
        raise ValueError("The external benchmark is not a bundled example")

    def local_file(match):
        path = "examples/" + folders.get(match[1], "flows/") + match[0]
        if not (ROOT / path).is_file():
            raise ValueError(f"Missing tutorial input {path}")
        return path

    command = run["script"].removeprefix("source abc.rc; ")
    return re.sub(r"\b(\w+)\.(?:blif|genlib)\b", local_file, command)


def validate(data):
    """Cross-check all measured fields against raw ABC logs and teach.py commands."""
    if data["abc"] != PIN:
        raise ValueError("Unexpected ABC revision in tutorials.json")
    expected = {}
    for design in DESIGNS:
        filename = design + (".aig" if design == "i10" else ".blif")
        for name, flow in flows.items():
            parts = ["source abc.rc"]
            if name.startswith("map"):
                parts.append("read_genlib teaching.genlib")
            parts.extend([f"read {filename}", "strash", flow, "print_stats", f"cec {filename}"])
            expected[design, name] = ("; ".join(filter(None, parts)), "equivalent")
    for design, name, flow, verdict in queries:
        expected[design, name] = (f"source abc.rc; {flow}; print_status", verdict)
    runs = {(r["design"], r["case"]): r for r in data["runs"]}
    if len(runs) != len(data["runs"]) or runs.keys() != expected.keys():
        raise ValueError("Missing, extra or duplicated tutorial cases")
    statuses = {"SATISFIABLE": 0, "UNSATISFIABLE": 1, "frame 2": 0, "proved": 1, "undecided": -1}
    for key, (command, verdict) in expected.items():
        run = runs[key]
        log = run["output"]
        if (run["script"], run["verdict"]) != (command, verdict):
            raise ValueError(f"Unexpected command or verdict for {key}")
        if verdict == "equivalent":
            if "Networks are equivalent" not in log or "NOT EQUIVALENT" in log:
                raise ValueError(f"Unconfirmed equivalence for {key}")
            actual = []
            for line in log.splitlines():
                if "i/o" not in line or "lev =" not in line:
                    continue
                fields = re.findall(r"\b(and|nd|lev|area|delay|choice|edge)\s*=\s*([0-9.]+)", line)
                actual.append({k: float(v) for k, v in fields})
            if len(actual) != (2 if key[1] == "dch4" else 1):
                raise ValueError(f"Unexpected number of statistics lines for {key}")
        else:
            code = statuses[verdict]
            actual = [{"status": code}]
            if not re.search(rf"\bStatus\s*=\s*{code}\b", log):
                raise ValueError(f"Incorrect status for {key}")
            if key[0] == "sat" and not re.search(rf"\b{verdict}\b", log):
                raise ValueError(f"Incorrect SAT result for {key}")
            if verdict == "proved" and "Property proved" not in log:
                raise ValueError(f"Missing proof for {key}")
            if verdict == "frame 2" and not re.search(r"CEX:.*\bFrame\s*=\s*2\b", log):
                raise ValueError(f"Missing witness frame for {key}")
        if actual != run["stats"]:
            raise ValueError(f"Statistics disagree with raw log for {key}")
    return runs


def grid(head, rows):
    def line(cells):
        return "| " + " | ".join(map(str, cells)) + " |"
    return "\n".join([line(head), line(["---"] * len(head))] + [line(row) for row in rows])


def circuit_table(runs, zh, name):
    first = "电路" if zh else "Design"
    fields = {
        "balance": ("strash", "balanced", "duplicate", "selective"),
        "if": ("lut3", "lut4", "area", "lut6"),
        "map": ("map", "mapArea"),
    }
    if name == "dch":
        head = [first, "`if -K 4`", "`choice`", "`dch` → `if -K 4`"]
    else:
        head = [first] + ["`" + (flows[case] or "strash") + "`" for case in fields[name]]
    rows = []
    for design in DESIGNS:
        row = ["`" + design + "`"]
        if name == "dch":
            direct = runs[design, "lut4"]["stats"][0]
            before, result = runs[design, "dch4"]["stats"]
            row.extend([f"{direct['nd']} / {direct['lev']}", before["choice"], f"{result['nd']} / {result['lev']}"])
        else:
            for case in fields[name]:
                values = runs[design, case]["stats"][-1]
                if name == "map":
                    cell = f"{values['nd']} / {values['area']:.2f} / {values['delay']:.2f}"
                else:
                    key = "and" if name == "balance" else "nd"
                    cell = f"{values[key]} / {values['lev']}"
                row.append(cell)
        rows.append(row)
    return grid(head, rows)


def circuit_comparison(runs, zh, name):
    def t(c, e):
        return c if zh else e

    if name == "balance":
        design, case = "adder8", "duplicate"
        lead = t("每格为 **与节点数 / AIG 层数**。第一列结果只做结构哈希，后三列分别从同一张图开始平衡。",
                 "Each entry gives **ANDs / AIG levels**. The first result is the hashed graph. Each balancing pass starts from that graph independently.")
        lesson = t(
            "`adder8` 的进位逐位传递，默认平衡仍有 18 层。允许复制后多出 8 个与节点，深度没变。`i10` 则能用额外 757 个与节点把 37 层降到 36 层。除非这一层能改善最终映射的时序，否则优先保留较小的图。",
            "The carry in `adder8` propagates bit by bit. Default balancing leaves 18 levels. Allowing duplication adds 8 ANDs without shortening the path. On `i10`, duplication buys one level, from 37 to 36, for 757 extra ANDs. Favor the smaller graph unless that level improves timing after mapping.")
        change = t("将 `balance -d` 换成 `balance` 或 `balance -s`，或删去这一步。",
                   "Replace `balance -d` with `balance` or `balance -s`, or omit the step.")
    elif name == "if":
        design, case = "adder8", "lut4"
        lead = t("每格为 **映射节点数 / 层数**。先固定四输入 LUT 比较目标，再改变宽度。",
                 "Each entry gives **mapped nodes / levels**. Compare objectives at four inputs per LUT before varying the width.")
        lesson = t(
            "若 `adder8` 的上限是 6 层，四输入默认解刚好达标。加 `-a` 省了 2 个节点，却回到 8 层。`mux16` 从三输入改为四输入可省 2 个节点，仍为 4 层。先按器件支持的宽度筛选，再在满足深度的结果中比较节点数。",
            "With a six-level budget for `adder8`, the default four-input solution just fits. Adding `-a` saves 2 nodes but takes 8 levels. On `mux16`, increasing width from three inputs to four saves 2 nodes at the same depth of 4. Restrict the search to supported widths, then compare counts among solutions that meet the depth budget.")
        change = t("只将 `if -K 4` 换成表头的另一条命令。", "Replace only `if -K 4` with another command from the header.")
    elif name == "dch":
        design, case = "mux16", "dch4"
        lead = t("两侧均为 **映射节点数 / LUT 层数**。中间的 `choice` 取自 `dch` 后、映射前的 `print_stats`。",
                 "Both sides report **mapped nodes / LUT levels**. Take `choice` from `print_stats` immediately after `dch`, before mapping.")
        lesson = t(
            "`mux16` 的中间图从 45 个与节点增至 90 个。映射后仍为 13 个节点，少了 1 层，代价是输入连接数 `edge` 从 45 增至 50。`adder8` 即使有 16 个选择，节点数与层数也没变。深度相同时可再查连接数，判断保留这一步是否值得。",
            "On `mux16` the intermediate graph grows from 45 ANDs to 90. Mapping still uses 13 nodes and saves one level, while input connections (`edge`) rise from 45 to 50. The 16 choices on `adder8` change neither count nor depth. When depths tie, check connections before keeping the extra step.")
        change = t("直接映射时删掉 `dch; print_stats;`，保留映射后的统计。", "For direct mapping remove `dch; print_stats;` and keep the final statistics.")
    else:
        design, case = "mux16", "map"
        lead = t("每格为 **单元数 / 面积 / 延迟**。两种模式使用同一份教学库，数值只适合在该模型内比较。",
                 "Each entry gives **cells / area / delay**. Both modes use the same teaching library. Compare values within that model.")
        lesson = t(
            "`mux16` 选 `-a` 可省 15 个单元，面积却只减少 4.00。尽管逻辑层数从 7 降到 4，延迟仍从 5.70 增至 6.00。不同门和引脚的延迟不同。假设要求时间为 5.80，这两个结果中只有默认解达标。",
            "For `mux16`, `-a` saves 15 cells but only 4.00 area units. Logic depth falls from 7 to 4 while delay rises from 5.70 to 6.00. Different gates and pins have different delays. With a hypothetical required time of 5.80, only the default result here meets the target.")
        change = t("只将 `map` 换成 `map -a`，再检查 `area` 和 `delay`。", "Change only `map` to `map -a` and recheck `area` and `delay`.")
    script = replay(runs[design, case])
    steps = t(f"从手册根目录启动已加载 `abc.rc` 的 ABC，运行 `{script}`。每次对照另开会话。{change}末尾的 `cec` 对照原始输入检查等价性。",
              f"Start ABC at the handbook root with `abc.rc` loaded. Run `{script}`. Use a fresh session for each comparison. {change} The final `cec` checks equivalence against the input.")
    note = t("`pilot` 在 `examples/`，其余三个 BLIF 在 `examples/lab/`。`i10` 是外部对照，手册不附该文件。参见[输入与复现方法](../experiments.md)。",
             "Find `pilot` in `examples/` and the other three BLIF designs in `examples/lab/`. The external `i10` input is not bundled. See [inputs and reproduction](../experiments.md).")
    return [lead, circuit_table(runs, zh, name), lesson, steps, note]

def sat_comparison(runs, zh):
    head = ["目标", "建立电路", "结果", "`Status`"] if zh else ["Target", "Build the circuit", "Result", "`Status`"]
    # The stored key "identical" is a historical label. Its script asks A AND NOT B.
    rows = []
    for name, label in [("AND", "a ∧ b"), ("XOR", "a ⊕ b"), ("zero", "0"),
                        ("different", "A ⊕ B"), ("identical", "A ∧ ¬B")]:
        run = runs["sat", name]
        start = replay(run).removesuffix("; sat; print_status")
        rows.append([label, "`" + start + "`", run["verdict"], run["stats"][0]["status"]])
    if zh:
        return [
            "令 A 为与门，B 为或门。每行从已加载 `abc.rc` 的新会话开始，先执行“建立电路”一列，再执行 `sat; print_status`。这里使用 `sat` 的默认预算。",
            grid(head, rows),
            "试输入 `01`。A 输出 0，B 输出 1，足以证明两者不等价。要推翻 A 蕴含 B，则必须让 A 输出 1、B 输出 0。四种输入都做不到，最后一行因此无解。只有倒数第二行的目标能检查两个方向上的差异。",
            "`Status = 0` 表示找到了让目标为 1 的输入。若你想证明某种行为不可能，应把违例接到目标输出，再寻找 `UNSATISFIABLE`。"]
    return [
        "Let A be AND and B be OR. Start a fresh ABC session with `abc.rc` loaded for each row. Run the command in the second column followed by `sat; print_status`, using the default SAT budget.",
        grid(head, rows),
        "Try `01`. A gives 0 and B gives 1, which disproves equivalence. Refuting the implication from A to B would require A to give 1 and B to give 0. None of the four inputs can do that, so the last row is unsatisfiable. The preceding XOR comparison catches differences in either direction.",
        "`Status = 0` means an input makes the target high. To prove a behavior impossible, connect the violation to the target output and look for `UNSATISFIABLE`."]


def pdr_comparison(runs, zh):
    head = ["输入", "命令", "`Status`", "结论"] if zh else ["Input", "Command", "`Status`", "Outcome"]
    outcomes = {"proved": ("证明安全", "Proved safe"), "frame 2": ("第 2 帧触发", "Violation in frame 2"),
                "undecided": ("未决", "Undecided")}
    rows = []
    for case in ("safe", "unsafe", "two", "three"):
        run = runs["pdr", case]
        read, _, engine, _ = replay(run).split("; ")
        path = read.rsplit("/", 1)[1]
        rows.append([f"`{path}`", f"`{engine}`", run["stats"][0]["status"], outcomes[run["verdict"]][not zh]])
    script = replay(runs["pdr", "two"])
    if zh:
        return [
            f"在加载 `abc.rc` 的新会话中运行 `{script}`。逐行复现时只替换输入文件名和求解命令。两个文件都在 `examples/flows/`。",
            grid(head, rows),
            "对 `bug.blif` 手算两拍。初始 `qr = 00`，每拍把 `en` 送入 q、旧 q 送入 r。连续给两次 1，得到 `00 → 10 → 11`，第 2 帧首次满足 `bad = q ∧ r`。图中互锁电路也只画了一条轨迹，覆盖所有输入序列的证明来自 PDR。",
            "这次 `bmc -F 2` 日志出现 `No output asserted in 3 frames.`，但 `Status = -1` 表示未决。增加到 `-F 3` 后，`CEX` 中的 `Frame = 2` 与 PDR 一致。若只要复现短反例，可试有界检查。若要证明错误永远不会发生，请检查 PDR 是否给出 `Property proved.`。"]
    return [
        f"Start a fresh session with `abc.rc` loaded and run `{script}`. To reproduce each row, substitute the input filename and solver command. Both files are in `examples/flows/`.",
        grid(head, rows),
        "Trace two steps of `bug.blif`. Start at `qr = 00`. Each step loads `en` into q and the old q into r. Two high inputs give `00 → 10 → 11`, first asserting `bad = q ∧ r` in frame 2. The interlock row in the figure is also just one trace. PDR supplies the proof over all input sequences.",
        "The `bmc -F 2` log says `No output asserted in 3 frames.` while `Status = -1` leaves the property undecided. With `-F 3`, the `CEX` field `Frame = 2` agrees with PDR. Try bounded checking for short witnesses. For an unbounded safety proof, look for PDR’s `Property proved.` message."]


def comparison(runs, lang, name):
    zh = lang == "zh"
    title = "### 对照实验" if zh else "### Controlled comparison"
    if name == "sat":
        content = sat_comparison(runs, zh)
    elif name == "pdr":
        content = pdr_comparison(runs, zh)
    else:
        content = circuit_comparison(runs, zh, name)
    return "\n\n".join([title, *content])


def insert_sections(text, lang, name, section):
    """Edit only this page's illustration and its named comparison subsection."""
    alt = ALT[name][lang == "en"]
    figure = f"![{alt}](../figures/{name}.svg)"
    first, second, third = (("何时用", "快速上手", "工作原理") if lang == "zh"
                            else ("When to use", "Quick start", "How it works"))
    if re.findall(r"^## (.+)$", text, re.M)[:3] != [first, second, third]:
        raise ValueError(f"Unexpected page structure for {lang}/{name}")
    prefix, rest = text.split(f"\n## {first}\n", 1)
    prefix = re.sub(r"^!\[.*?\]\(\.\./figures/" + re.escape(name) + r"\.svg\)\n?", "", prefix, flags=re.M)
    before, after = rest.split(f"\n## {third}\n", 1)
    title = section.splitlines()[0]
    own_section = r"^" + re.escape(title) + r"\n.*?(?=^#{1,3} |\Z)"
    before = re.sub(own_section, "", before, flags=re.M | re.S)
    result = (prefix.rstrip() + "\n\n" + figure + f"\n\n## {first}\n" + before.rstrip()
              + "\n\n" + section + f"\n\n## {third}\n" + after)
    fences = r"```abc\n.*?\n```"
    if re.findall(fences, result, re.S) != re.findall(fences, text, re.S):
        raise ValueError(f"Refusing to change existing examples in {lang}/{name}")
    if result.count(figure) != 1 or result.count(title) != 1:
        raise ValueError(f"Duplicate generated sections in {lang}/{name}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify evidence and generated files without writing")
    args = parser.parse_args()
    data = json.loads((ROOT / "data/evidence/tutorials.json").read_text(encoding="utf-8"))
    runs = validate(data)
    changed = {}
    for lang, pages in assets(data).items():
        base = ROOT / "docs" / lang
        for name, states in pages.items():
            svg = states[0] + "\n"
            ElementTree.fromstring(svg)
            target = base / "figures" / (name + ".svg")
            if not target.is_file() or target.read_text(encoding="utf-8") != svg:
                changed[target] = svg
            path = base / "commands" / (name + ".md")
            old = path.read_text(encoding="utf-8")
            updated = insert_sections(old, lang, name, comparison(runs, lang, name))
            if updated != old:
                changed[path] = updated
    if changed and args.check:
        raise SystemExit("Stale tutorial files\n" + "\n".join(str(p.relative_to(ROOT)) for p in changed))
    for path, content in changed.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"Verified {len(runs)} runs and 12 bilingual page/figure pairs. Updated {len(changed)} files.")


if __name__ == "__main__":
    main()
