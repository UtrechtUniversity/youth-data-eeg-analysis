"""Generate the call-stack page of the documentation from the pipeline code.

Reads every ``.m`` file in ``<code>/functions`` (and ``<code>/main_script.m``),
finds which of those functions each file calls, and writes a Markdown page with
one call graph per stage script and a table of every function with what it
does, what it calls and where it is called from.

Usage:
    python scripts/gen_callstack.py [CODE_DIR] [OUTPUT_FILE]

Defaults: ``code`` and ``docs/reference/call-stack.md``.

How calls are found: comments are removed, then a call is
  * a word in the code that is the name of a pipeline function (this includes
    command syntax such as ``setOptionsPreproc`` and function handles such as
    ``@calculateSWP``), unless it follows a dot (``cfg.saveData`` is a field,
    not a call);
  * a name inside the text of ``eval``, ``evalc``, ``feval`` or ``str2func``,
    which run that text as code (``evalc('x = preprocResample(cfg);')``);
  * a function that is run by name with ``feval(name, ...)``, where ``name``
    is read from a setting (``name = ft_getopt(cfg, 'trialfun')``): the call
    goes to the functions that are given as that setting somewhere in the code
    (``OPTIONS.PREPROC.trialfun = 'trialfunYOUthConnectivity'``). The file that
    only stores the name does not call it.
Any other quoted text (messages, labels, field names) is ignored. Calls are
kept in the order in which they first appear in the code. A few names are
aliases: the stage scripts are copied into every analysis folder under a fixed
name (``preprocessingData`` and so on), the settings templates as
``setOptionsPreproc`` and so on.
"""

import re
import sys
from pathlib import Path

# names used in the scripts that are not the file names of the code
ALIASES = {
    "setOptionsPreproc": ["setOptions_preproc"],
    "setOptionsPower": ["setOptions_power"],
    "setOptionsNetmet": ["setOptions_netmet"],
    "preprocessingData": [
        "preprocessingData_standard",
        "preprocessingData_parfor",
        "preprocessingData_withoutSave",
        "preprocessingData_parfor_withoutSave",
    ],
    "powerEstimates": [
        "powerEstimates_standard",
        "powerEstimates_parfor",
        "powerEstimates_withoutSave",
        "powerEstimates_parfor_withoutSave",
    ],
    "networkMetrics": [
        "networkMetrics_standard",
        "networkMetrics_parfor",
        "networkMetrics_withoutSave",
        "networkMetrics_parfor_withoutSave",
    ],
}

# the stage scripts the call graphs start from
ROOTS = {
    "Preprocessing": "preprocessingData_standard",
    "Power estimates": "powerEstimates_standard",
    "Network metrics": "networkMetrics_standard",
}

# scripts that have no entry in the function index, and the page that describes them
SCRIPT_PAGES = {
    "main_script": "../getting-started/first-run.md",
}

# the stage scripts come in variants that make the same calls; the graphs show
# only the "standard" one, the tables list all of them
VARIANT = re.compile(r"^(preprocessingData|powerEstimates|networkMetrics)_(parfor|withoutSave|parfor_withoutSave)$")


WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
STRING = r"(?<![\w)\]}'.])'(?:[^'\n]|'')*'|\"[^\"\n]*\""
EVAL_STRING = re.compile(r"\b(?:evalc?|feval|str2func)\s*\(\s*(" + STRING + ")")
ASSIGNED = re.compile(r"\.(\w+)\s*=\s*'(\w+)'")
GETOPT = re.compile(r"(\w+)\s*=\s*ft_getopt\(\s*\w+\s*,\s*'(\w+)'")
FEVAL_VAR = re.compile(r"\bfeval\(\s*([A-Za-z_]\w*)")


def strip_comments(text):
    """Remove % comments and %{ %} blocks, but keep text inside quotes."""
    out_lines = []
    in_block = False
    for line in text.splitlines():
        stripped = line.strip()
        if in_block:
            if stripped == "%}":
                in_block = False
            continue
        if stripped == "%{":
            in_block = True
            continue
        res = []
        in_str = False
        quote = ""
        prev = ""
        i = 0
        while i < len(line):
            c = line[i]
            if in_str:
                res.append(c)
                if c == quote:
                    # a doubled quote is an escaped quote
                    if i + 1 < len(line) and line[i + 1] == quote:
                        res.append(line[i + 1])
                        i += 1
                    else:
                        in_str = False
            elif c == "%":
                break
            elif c == '"':
                in_str, quote = True, '"'
                res.append(c)
            elif c == "'" and not (prev.isalnum() or prev in "_)]}'."):
                in_str, quote = True, "'"
                res.append(c)
            else:
                res.append(c)
            if not c.isspace():
                prev = c
            i += 1
        out_lines.append("".join(res))
    return "\n".join(out_lines)


def doc_paragraph(text):
    """First paragraph of the docstring, as one line.

    The docstring is the comment block after the function line (or, in a
    script, after its ``%%`` title). The paragraph ends at the first empty
    comment line.
    """
    para = []
    for line in text.splitlines():
        s = line.strip()
        if not para and (not s or s.startswith("function")):
            continue
        if not s.startswith("%"):
            break
        if s.startswith("%%"):  # section title of a script
            if para:
                break
            continue
        s = s.lstrip("%").strip()
        if not s:
            if para:
                break
            continue
        para.append(s)
    return " ".join(para)


def find_calls(text, names, assigned):
    """Calls made by one file: a list of (function, position), in code order."""
    found = []
    stripped = strip_comments(text)
    # variables that hold a setting read with ft_getopt(cfg, 'field')
    settings = {}
    for m in GETOPT.finditer(stripped):
        settings.setdefault(m.group(1), []).append(m.group(2))
    for ln, line in enumerate(stripped.splitlines()):
        code = re.sub(STRING, lambda m: " " * len(m.group()), line)
        hits = []
        for m in WORD.finditer(code):
            if m.start() > 0 and code[m.start() - 1] == ".":
                continue  # a field name, e.g. cfg.saveData
            hits.append((m.start(), m.group()))
        for m in EVAL_STRING.finditer(line):
            for w in WORD.finditer(m.group(1)):
                hits.append((m.start(1) + w.start(), w.group()))
        for m in FEVAL_VAR.finditer(code):
            for field in settings.get(m.group(1), []):
                for name in sorted(assigned.get(field, [])):
                    hits.append((m.start(), name))
        for col, w in sorted(hits):
            for target in [w] + ALIASES.get(w, []):
                if target in names:
                    found.append((target, (ln, col)))
    return found


def main():
    code = Path(sys.argv[1] if len(sys.argv) > 1 else "code")
    outfile = Path(sys.argv[2] if len(sys.argv) > 2 else "docs/reference/call-stack.md")
    funcdir = code / "functions"
    if not funcdir.is_dir():
        sys.exit(f"{funcdir} not found. Put (a link to) the pipeline code in '{code}'.")

    files = {p.stem: p for p in sorted(funcdir.glob("*.m"))}
    if (code / "main_script.m").exists():
        files["main_script"] = code / "main_script.m"
    names = set(files)

    texts = {n: p.read_text(errors="replace") for n, p in files.items()}

    # names given to a setting somewhere, e.g. OPTIONS.PREPROC.trialfun = 'name'
    assigned = {}
    for t in texts.values():
        for field, value in ASSIGNED.findall(strip_comments(t)):
            if value in names:
                assigned.setdefault(field, set()).add(value)

    # calls[n]: what n calls, in the order of first appearance in its code
    calls = {}
    for n, t in texts.items():
        ordered = []
        for target, _ in find_calls(t, names, assigned):
            if target != n and target not in ordered:
                ordered.append(target)
        calls[n] = ordered

    called_by = {n: set() for n in names}
    for n, used in calls.items():
        for u in used:
            called_by[u].add(n)

    # which functions are in the function index (to link to)
    indexed = set()
    idx = outfile.parent / "function-index.md"
    if idx.exists():
        indexed = set(re.findall(r"^### `(\w+)`", idx.read_text(), flags=re.M))

    def link(n):
        if n in indexed:
            return f"[`{n}`](function-index.md#{n.lower()})"
        if n in SCRIPT_PAGES:
            return f"[`{n}`]({SCRIPT_PAGES[n]})"
        return f"`{n}`"

    upper = {n.upper(): n for n in names if len(n) >= 4}

    def describe(text, me):
        """Docstring paragraph with the docstring markup turned into Markdown."""
        d = doc_paragraph(text).replace("``", "`").replace("|", "\\|")

        def name(m):
            w = m.group(0)
            if w in upper:
                return f"`{me}`" if upper[w] == me else link(upper[w])
            if w.startswith("FT_"):
                return f"`{w.lower()}`"
            return w

        return re.sub(r"(?<![`\w])[A-Z][A-Z0-9_]{3,}(?![`\w])", name, d)

    md = []
    md.append("---\nicon: lucide/layers\n---\n")
    md.append("# Call stack\n")
    md.append(
        "<!-- This page is generated by scripts/gen_callstack.py. Do not edit it by hand. -->\n"
    )
    md.append(
        "Which function calls which. This page covers **every** function in the "
        "`functions` folder (and `main_script`), and is built automatically from "
        "the code, so it always matches the version it was generated from. For a "
        "global overview of what the stages do, see the [Pipeline map](pipeline-map.md).\n"
    )
    md.append(
        "!!! info \"How to read it\"\n"
        "    An arrow from *A* to *B* means that the code of *A* calls *B*. "
        "Each diagram starts at a script and shows everything it calls, top to "
        "bottom in the order of the calls in its code.\n"
        "\n"
        "    A function that is called from several places is drawn in full the "
        "first time it is called. At every later call it appears again as a "
        "box with a dashed outline and without its own calls, so that the "
        "order of the calls stays visible.\n"
    )

    # ---- one graph per script
    md.append("## 🕸️ Call graphs\n")
    md.append(
        "`main_script` is where everything starts. Only the `_standard` version "
        "of each stage script is drawn; its `_parfor`, `_withoutSave` and "
        "`_parfor_withoutSave` variants make the same calls (they are listed "
        "in the table below).\n"
    )

    def graph(title, root, stop=()):
        """Mermaid tree from ``root``.

        Mermaid keeps the order in which nodes are defined only when no node
        has several parents, so a function that is reached again is drawn as
        a new leaf instead of an arrow back to the first one.
        """
        nodes, edges = [], []   # nodes: (id, name, repeat)
        expanded = set()
        count = {}

        def new_id(n, repeat):
            if not repeat:
                return n
            count[n] = count.get(n, 0) + 1
            return f"{n}__again{count[n]}"

        def visit(n, nid):
            expanded.add(n)
            if n in stop:
                return
            for u in calls[n]:
                if VARIANT.match(u):
                    continue
                repeat = u in expanded
                uid = new_id(u, repeat)
                nodes.append((uid, u, repeat))
                edges.append((nid, uid))
                if not repeat:
                    visit(u, uid)

        nodes.append((root, root, False))
        visit(root, root)
        lines = ["```mermaid", "graph LR"]
        lines.append("    classDef main fill:#4a90d9,stroke:#2c5f8a,color:#fff")
        lines.append("    classDef again fill:none,stroke-dasharray:4 3")
        for nid, n, repeat in nodes:
            cls = ":::again" if repeat else (":::main" if nid == root else "")
            lines.append(f'    {nid}["{n}"]{cls}')
        for a, b in edges:
            lines.append(f"    {a} --> {b}")
        lines.append("```\n")
        md.append(f"### {title}\n")
        md.append("\n".join(lines))

    stage_scripts = set(ROOTS.values())
    if "main_script" in names:
        graph("Entry point", "main_script", stop=stage_scripts)
        # the entry point calls the stage scripts through their variants
        # (see the note above), so show the standard ones below it
    for title, root in ROOTS.items():
        if root in names:
            graph(title, root)

    # ---- every function
    md.append("## 📋 Every function\n")
    md.append(
        "For each function: what it does (the first paragraph of its "
        "documentation), what it calls, and where it is called from. Names with "
        "a link have an entry in the [Function index](function-index.md).\n"
    )
    md.append("| Function | Description | Calls | Called by |")
    md.append("|---|---|---|---|")
    for n in sorted(names, key=str.lower):
        desc = describe(texts[n], n)
        uses = ", ".join(link(u) for u in calls[n]) or "–"
        by = ", ".join(link(u) for u in sorted(called_by[n])) or "–"
        md.append(f"| {link(n)} | {desc} | {uses} | {by} |")
    md.append("")

    outfile.parent.mkdir(parents=True, exist_ok=True)
    outfile.write_text("\n".join(md) + "\n")
    n_edges = sum(len(v) for v in calls.values())
    print(f"{outfile}: {len(names)} functions, {n_edges} calls")


if __name__ == "__main__":
    main()
