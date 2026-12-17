#!/usr/bin/env python3
"""Convert each paper's LaTeX manuscript to clean, LLM-readable content.

Runs LOCALLY (needs the git-ignored sources/ and pandoc). For every paper in
papers.yaml with a `tex_main`, it converts the FINAL manuscript .tex to:

  content/<slug>.md    Markdown with math kept in TeX math mode ($...$, $$...$$)
  content/<slug>.html  HTML body fragment with math as \\(...\\)/\\[...\\] (MathJax)

Both are committed; build.py (which runs in CI with no sources/ and no pandoc)
renders the site from them. Each conversion is verified against the paper's
final PDF — the manuscript text must overlap the PDF text, or we refuse to
publish it (guards against using an outdated/wrong .tex).

Usage:  ./.venv/bin/python tex_to_content.py [slug ...]
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

import fitz  # PyMuPDF
import yaml

ROOT = Path(__file__).parent.resolve()
SOURCES = ROOT / "sources"
CONTENT = ROOT / "content"
MIN_OVERLAP = 0.55  # fraction of PDF vocabulary that must appear in the tex text
PANDOC_TIMEOUT = 900  # seconds; a runaway macro expansion fails loudly instead of hanging
# Paper-defined macros whose one argument is a file to \input (table sizers etc.).
INPUT_WRAPPERS = ("fullwidthtable",)


def flatten(path: Path, root: Path, seen: set[Path] | None = None,
            paths: dict[str, str] | None = None) -> str:
    """Inline \\input/\\include recursively so we can feed one string to pandoc.

    Reads only; never writes to sources/. Missing includes (e.g. the shared
    jwstyle.tex that wasn't uploaded) are dropped so their macros stay raw.
    Path macros (\\newcommand{\\alarpath}{../experiment/} used as
    \\input{\\alarpath tables/x.tex}) are expanded in the file name.
    """
    seen = seen if seen is not None else set()
    text = path.read_text(errors="ignore")
    live = "\n".join(l for l in text.splitlines() if not re.match(r"\s*%", l))
    paths = dict(paths or {})
    for d in re.finditer(r"\\(?:newcommand\*?\{\\([A-Za-z]+)\}|def\\([A-Za-z]+))\{([^{}\\%]*)\}", live):
        paths[d.group(1) or d.group(2)] = d.group(3)

    def repl(m: re.Match) -> str:
        name = re.sub(r"\\([A-Za-z]+) ?", lambda k: paths.get(k.group(1), k.group(0)),
                      m.group(1).strip())
        for base in (root, path.parent):
            for cand in (base / name, (base / name).with_suffix(".tex"),
                         Path(f"{base / name}.tex")):
                if cand.exists() and cand not in seen:
                    seen.add(cand)
                    return "\n" + flatten(cand, root, seen, paths) + "\n"
        return ""  # missing include -> drop

    # only act on non-commented lines. INPUT_WRAPPERS are paper macros that
    # wrap \input (e.g. \fullwidthtable{file}); inlining their file directly
    # keeps pandoc from expanding the macro body, which can recurse forever.
    out = []
    pat = r"\\(?:" + "|".join(("input", "include", *INPUT_WRAPPERS)) + r")\{([^}]+)\}"
    for line in text.splitlines():
        if re.match(r"\s*%", line):
            continue
        out.append(re.sub(pat, repl, line))
    return "\n".join(out)


def _unwrap(t: str, cmd: str) -> str:
    """Replace \\cmd{...} with its inner content (brace-matched)."""
    tag = "\\" + cmd + "{"
    out, i = [], 0
    while (j := t.find(tag, i)) >= 0:
        out.append(t[i:j])
        k, depth = j + len(tag), 1
        while k < len(t) and depth:
            depth += (t[k] == "{") - (t[k] == "}")
            k += 1
        out.append(t[j + len(tag):k - 1])
        i = k
    out.append(t[i:])
    return "".join(out)


def _unwrap_n(t: str, cmd: str, skip: int) -> str:
    """Replace \\cmd{a}...{content} with content, skipping `skip` leading args."""
    tag = "\\" + cmd
    out, i = [], 0
    while (j := t.find(tag, i)) >= 0:
        out.append(t[i:j])
        k = j + len(tag)
        groups = []
        while len(groups) <= skip and k < len(t):
            while k < len(t) and t[k] in " \n\t":
                k += 1
            if k < len(t) and t[k] == "[":            # optional arg
                depth = 1; k += 1
                while k < len(t) and depth:
                    depth += (t[k] == "[") - (t[k] == "]"); k += 1
                continue
            if k >= len(t) or t[k] != "{":
                break
            depth, start = 1, k + 1; k += 1
            while k < len(t) and depth:
                depth += (t[k] == "{") - (t[k] == "}"); k += 1
            groups.append(t[start:k - 1])
        out.append(groups[skip] if len(groups) > skip else "")
        i = k
    out.append(t[i:])
    return "".join(out)


def _normalize_tables(t: str) -> str:
    """Rewrite tabularx/tabu into plain tabular pandoc can parse."""
    t = re.sub(r"\\begin\{tabularx\}\{[^}]*\}\{([^}]*)\}",
               lambda m: r"\begin{tabular}{" + re.sub(r"X(\[[^\]]*\])?", "l", m.group(1)) + "}", t)
    t = t.replace(r"\end{tabularx}", r"\end{tabular}")
    t = re.sub(r"\\begin\{tabu\}(?:\s*to\s*[^\{]*?)?\{([^}]*)\}",
               lambda m: r"\begin{tabular}{" + re.sub(r"X(\[[^\]]*\])?", "l", m.group(1)) + "}", t)
    t = t.replace(r"\end{tabu}", r"\end{tabular}")
    # pandoc drops a table whose \multicolumn column spec contains @{}
    t = re.sub(r"(\\multicolumn\{\d+\}\{)(?:@\{\})?([lcr|]+)(?:@\{\})?\}", r"\1\2}", t)
    # Custom column types (\newcolumntype{Y}{...}) make pandoc give up on the
    # table, which also leaves its \label unnumbered; treat them as centered.
    custom = "".join(sorted(set(re.findall(r"\\newcolumntype\{([A-Za-z])\}", t))))
    if custom:
        letter = re.compile(r"(?<![\\A-Za-z])[" + custom + r"](?![A-Za-z])")
        out, i, tag = [], 0, r"\begin{tabular}{"
        while (j := t.find(tag, i)) >= 0:
            k, depth = j + len(tag), 1
            while k < len(t) and depth:
                depth += (t[k] == "{") - (t[k] == "}")
                k += 1
            out.append(t[i:j + len(tag)] + letter.sub("c", t[j + len(tag):k - 1]) + "}")
            i = k
        out.append(t[i:])
        t = "".join(out)
    return t


def _blockarray(m: re.Match) -> str:
    """blkarray's labelled matrix -> plain array (MathJax has no blockarray):
    a rule under the column labels, row labels kept as text."""
    body = re.sub(r"\\mbox\{(?:\\(?:footnotesize|small|scriptsize|tiny)\s*)?", r"\\text{", m.group(2))
    body = re.sub(r"\\begin\{block\}\{[^}]*\}", r"\\hline ", body).replace(r"\end{block}", "")
    return r"\begin{array}{" + m.group(1) + "}" + body + r"\end{array}"


def _algorithms(t: str) -> str:
    """algpseudocode boxes -> "Algorithm n: title" plus a nested numbered list.

    Pandoc keeps only the \\State text, losing the title and loop conditions.
    """
    count = 0

    def box(m: re.Match) -> str:
        nonlocal count
        count += 1
        title = []
        body = re.sub(r"\\label\{[^}]*\}", "", m.group(1))
        body = _replace_macro(body, "caption", 1, lambda a: title.append(a[0]) or "")
        body = re.sub(r"\\(begin|end)\{algorithmic\}(\[\d*\])?", "", body)
        opened, closed = r"\begin{enumerate}", r"\end{enumerate}"
        for cmd, word in (("For", "for"), ("ForAll", "for all"), ("While", "while"), ("If", "if")):
            body = _replace_macro(body, cmd, 1, lambda a, w=word: rf"\item \textbf{{{w}}} {a[0]}: {opened}")
        body = re.sub(r"\\Repeat\b", lambda _: rf"\item \textbf{{repeat}}: {opened}", body)
        body = _replace_macro(body, "Until", 1, lambda a: rf"{closed} \item \textbf{{until}} {a[0]}")
        body = re.sub(r"\\End(For|While|If)\b", lambda _: closed, body)
        body = re.sub(r"\\State\b", lambda _: r"\item ", body)
        name = f"Algorithm {count}" + (f": {title[0]}" if title else "")
        return f"\n\n\\textbf{{{name}}}\n\n{opened}{body.strip()}{closed}\n\n"
    return re.sub(r"\\begin\{algorithm\}(?:\[[^\]]*\])?(.*?)\\end\{algorithm\}", box, t, flags=re.S)


def fix_tex(t: str) -> str:
    """Neutralize constructs pandoc's LaTeX reader can't parse or mis-handles."""
    t = re.sub(r"\\cite[a-zA-Z]*<[^>]*>", r"\\cite", t)      # \cite<see>{k} -> \cite{k}
    # apacite textual citations pandoc drops -> natbib \citet (author (year))
    t = re.sub(r"\\(shortciteA|citeA|citeN)\b", r"\\citet", t)
    # natbib's \cite is textual, "Hoover (1941)"; pandoc would print "(Hoover 1941)"
    if re.search(r"(?m)^[^%\n]*\\usepackage(\[[^\]]*\])?\{natbib\}", t):
        t = re.sub(r"\\cite(?=\s*[\[{])", r"\\citet", t)
    # hand-made parentheses "(see \citealt{a,b} for reviews)" -> one \citep
    t = re.sub(r"\(([^()\[\]\\]*?)\s*\\citealt\{([^}]*)\}\s*([^()\[\]\\]*)\)", r"\\citep[\1][\3]{\2}", t)
    # pandoc can't resolve label keys with spaces (\label{tab:duration averages})
    t = re.sub(r"\\(label|ref|eqref|autoref|cref|Cref)\{([^}]*\s[^}]*)\}",
               lambda m: "\\" + m.group(1) + "{" + re.sub(r"\s+", "_", m.group(2).strip()) + "}", t)
    # layout lengths; a space between the arguments makes pandoc print "-2cm"
    t = re.sub(r"\\(addtolength|setlength)\s*\{[^{}]*\}\s*\{[^{}]*\}", "", t)
    t = re.sub(r"\\begin\{blockarray\}\{([^}]*)\}(.*?)\\end\{blockarray\}", _blockarray, t, flags=re.S)
    # old-style small caps {\sc X} / \mbox{\sc X}: MathJax prints "\sc" raw
    t = re.sub(r"(?:\\mbox|\\text)?\{\\sc\s+([^{}]*)\}", r"\\textsc{\1}", t)
    t = re.sub(r"\\cmidrule(\([^)]*\))?\s*\{[^}]*\}", "", t)  # partial rules leak as cells
    t = re.sub(r"\\cline\{[^}]*\}", "", t)
    t = _algorithms(t)
    t = _normalize_tables(t)
    t = _unwrap_n(t, "makebox", 0)                           # \makebox[w][c]{T} -> T
    t = _unwrap_n(t, "resizebox", 2)                         # \resizebox{w}{h}{T} -> T
    t = _unwrap_n(t, "scalebox", 1)                          # \scalebox{s}{T} -> T
    t = _unwrap_n(t, "adjustbox", 1)
    for cmd in ("centerline", "mbox", "hbox"):               # wrappers around block envs
        t = _unwrap(t, cmd)
    # Figure layout macros (wealth-of-stagnation): images aren't published, so
    # \panelgraphic{graphic}{headings} keeps just its panel headings, each
    # \panelheading{pos}{T} becomes bold T, and \exhibitnote{X} a "Notes:" line.
    t = _replace_macro(t, "panelgraphic", 2, lambda a: a[1])
    t = _replace_macro(t, "panelheading", 2, lambda a: r"\textbf{" + a[1] + "} ")
    t = _replace_macro(t, "exhibitnote", 1, lambda a: "\n\n\\emph{Notes:} " + a[0] + "\n\n")
    return t


def _replace_macro(t: str, cmd: str, nargs: int, fn) -> str:
    """Replace each use \\cmd{a1}...{an} with fn([a1..an]) (brace-matched args).

    Only exact uses followed by `nargs` brace groups are touched, so the
    macro's own \\newcommand{\\cmd} and longer names (\\cmdbox) are left alone.
    """
    head = re.compile(r"\\" + cmd + r"(?![A-Za-z])")
    out, i = [], 0
    while m := head.search(t, i):
        k, args = m.end(), []
        while len(args) < nargs:
            while k < len(t) and t[k] in " \t\n":
                k += 1
            if k >= len(t) or t[k] != "{":
                break
            depth, start = 1, k + 1
            k += 1
            while k < len(t) and depth:
                depth += (t[k] == "{") - (t[k] == "}")
                k += 1
            args.append(t[start:k - 1])
        if len(args) < nargs:                  # not a use (e.g. \newcommand{\cmd})
            out.append(t[i:m.end()])
            i = m.end()
            continue
        out.append(t[i:m.start()])
        out.append(fn(args))
        i = k
    out.append(t[i:])
    return "".join(out)


def aux_labels(main: Path) -> dict[str, tuple[str, str]]:
    """Label -> (number as printed in the PDF, kind such as "figure"), from the
    .aux files of its build.

    Optional: upload <main>.aux (and the .aux of each \\externaldocument, e.g.
    an online appendix) beside the main .tex. Pandoc doesn't number equations,
    so without it "Equation~\\ref{eq:x}" comes out as "Equation ".
    """
    tex = main.read_text(errors="ignore")
    docs = [(m.group(1) or "", m.group(2)) for m in re.finditer(
        r"(?m)^[^%\n]*?\\externaldocument(?:\[([^\]]*)\])?(?:\[[^\]]*\])?\{([^}]+)\}", tex)]
    labels = {}
    for prefix, name in [*docs, ("", main.stem)]:   # the paper's own labels win
        aux = main.parent / f"{name}.aux"
        if aux.exists():
            text = aux.read_text(errors="ignore")
            # kind: cleveref's "@cref" twin if there is one, else hyperref's anchor (figure.caption.1)
            kinds = dict(re.findall(r"\\newlabel\{([^}]+)@cref\}\{\{\[([a-z]*)\]", text))
            for m in re.finditer(r"(?m)^\\newlabel\{([^}]+)\}\{\{([^{}]*)\}(.*)$", text):
                key, num, rest = m.groups()
                anchor = re.search(r"\{([a-z]+)\*?\.[^{}]*\}\{[^{}]*\}\}\s*$", rest)
                labels[prefix + key] = (num, kinds.get(key) or (anchor.group(1) if anchor else ""))
    return labels


def _named_ref(cmd: str, keys: list[str], labels: dict[str, tuple[str, str]]) -> str | None:
    """\\autoref/\\cref/\\Cref -> "Figure 3", "Sections 2.1 and 2.2" as the PDF prints them."""
    if not keys or any(k not in labels for k in keys):
        return None
    kind = labels[keys[0]][1]
    kind = "section" if kind in ("subsection", "subsubsection") else kind
    if not kind:
        return None
    nums = [f"({labels[k][0]})" if kind == "equation" and cmd != "autoref" else labels[k][0] for k in keys]
    name = kind if cmd == "cref" or (cmd == "autoref" and kind == "section") else kind.capitalize()
    joined = nums[0] if len(nums) == 1 else ", ".join(nums[:-1]) + " and " + nums[-1]
    return f"{name}{'s' if len(nums) > 1 else ''}~{joined}"


def resolve_refs(t: str, labels: dict[str, tuple[str, str]]) -> str:
    """\\ref{x} -> 34, \\eqref{x} -> (34), \\autoref/\\cref{x} -> Figure 34 for
    labels the .aux knows, and \\tag each labeled display with its number so the reader can see which is (34)."""
    def tag(m: re.Match) -> str:
        env, body = m.group(1), m.group(2)
        if env == "equation":   # tag the whole display (its label may sit in a split)
            ks = [k for k in re.findall(r"\\label\{([^}]+)\}", body) if k in labels]
            if ks and not re.search(r"\\(tag|nonumber|notag)\b", body):
                body = body.rstrip() + f"\\tag{{{labels[ks[0]][0]}}}\n"
        else:                   # multi-row displays: tag each labeled row
            body = re.sub(r"\\label\{([^}]+)\}", lambda k: k.group(0) + (
                f"\\tag{{{labels[k.group(1)][0]}}}" if k.group(1) in labels else ""), body)
        return f"\\begin{{{env}}}{body}\\end{{{env}}}"
    if labels:
        t = re.sub(r"\\begin\{(equation|align|eqnarray|gather)\}(.*?)\\end\{\1\}", tag, t, flags=re.S)

    def sub(m: re.Match) -> str:
        cmd, key = m.group(1), m.group(2)
        if cmd in ("autoref", "cref", "Cref"):
            return _named_ref(cmd, [k.strip() for k in key.split(",")], labels) or m.group(0)
        if key not in labels:
            return m.group(0)
        num = labels[key][0]
        return f"({num})" if cmd == "eqref" else num
    return re.sub(r"\\(ref|eqref|autoref|cref|Cref)\*?\{([^}]+)\}", sub, t)


def pandoc(main: str, cwd: Path, to: str, extra: list[str]) -> str:
    src = fix_tex(resolve_refs(flatten(cwd / main, cwd), aux_labels(cwd / main)))
    cmd = ["pandoc", "-f", "latex", "-t", to, "--wrap=none", *extra]
    r = subprocess.run(cmd, cwd=cwd, input=src, capture_output=True, text=True,
                       timeout=PANDOC_TIMEOUT)
    if r.returncode != 0:
        raise RuntimeError(f"pandoc failed ({to}):\n{r.stderr[:1200]}")
    return r.stdout


# Residual LaTeX to strip from converted output (math-mode noise pandoc keeps).
_MATH_NOISE = [
    (re.compile(r"\\label\{[^}]*\}"), ""),                      # equation labels
    (re.compile(r"\\(vspace|hspace|vphantom|phantom|hphantom)\*?\{[^{}]*\}"), ""),
    (re.compile(r"\\rotatebox\{[^}]*\}\{([^{}]*)\}"), r"\1"),   # keep inner content
    (re.compile(r"\\setcounter\{[^}]*\}\{[^}]*\}"), ""),
    (re.compile(r"\\mathds\{1\}"), r"\\mathbb{1}"),
    (re.compile(r"\\(footnotesize|scriptsize|normalsize|small|large|Large|huge|"
                r"displaystyle|textstyle|nonumber|notag)\b"), ""),
]


def _strip_math_noise(s: str) -> str:
    for pat, rep in _MATH_NOISE:
        s = pat.sub(rep, s)
    return s


def _strip_common(s: str) -> str:
    """Cleanups common to markdown and HTML output."""
    s = s.replace("`<!-- -->`{=html}", "").replace("<!-- -->", "")
    s = re.sub(r"\{=html\}", "", s)
    s = s.replace('\\"', '"')                                   # unescape quotes
    # stray table/spacing tokens pandoc emits from unconverted layout
    s = re.sub(r"(?m)^\s*(to \.?\d[\d.]*|-?\d+(?:\.\d+)?(?:cm|in|pt|em))\s*$", "", s)
    s = re.sub(r"<span>-?\d+(?:\.\d+)?(?:cm|in|pt|em)</span>", "", s)
    s = re.sub(r"\*\*\[\]\*\*|(?<=\s)\[\](?=\s)", "", s)        # stray empty [] markers
    # redundant equation env inside $$/\[ ... \] display delimiters trips MathJax
    s = re.sub(r"\\(begin|end)\{equation\*?\}", "", s)
    # a `tabular` used only to lay out aligned-equation columns inside math:
    # flatten into a single stacked \begin{aligned} block so MathJax renders it.
    if "\\begin{tabular}" in s:
        s = re.sub(r"\\begin\{tabular\}\{[^}]*\}", "", s)
        s = s.replace(r"\end{tabular}", "")
        s = re.sub(r"\$\s*\\begin\{aligned\}(\[[a-z]\])?", r"\\begin{aligned}", s)
        s = re.sub(r"\\end\{aligned\}\s*\$", r"\\end{aligned}", s)
        # merge adjacent aligned blocks (column gap "& &" / "& {1cm} &") into one
        s = re.sub(r"\\end\{aligned\}\s*&[^&]*&\s*\\begin\{aligned\}(\[[a-z]\])?",
                   r"\\\\", s)
    return _strip_math_noise(s)


def clean_md(md: str) -> str:
    """Strip pandoc cross-ref cruft and non-content bits, keep text + TeX math."""
    # Dangling refs to unnumbered targets: "([\[eq:x\]](#eq:x))" -> drop (+ wrapping parens)
    md = re.sub(r"\(?\[\\?\[[^\]]*\\?\]\]\(#[^)]*\)\)?", "", md)
    md = re.sub(r"\[\]\{#[^}]*\}", "", md)                      # anchor of a \label in text
    md = re.sub(r"\[([^\]]+)\]\(#[^)]*\)\{[^}]*\}", r"\1", md)   # [2](#sec){...} -> 2
    md = re.sub(r"\[([^\]]+)\]\(#[^)]*\)", r"\1", md)            # [2](#sec) -> 2
    md = re.sub(r"\{#[^}]*\}", "", md)                          # {#sec:foo}
    md = re.sub(r"\{[^}\n]*reference-type[^}\n]*\}", "", md)     # {reference-type=...}
    md = re.sub(r"\{\.[^}\n]*\}", "", md)                       # {.class}
    md = re.sub(r"^:::.*$", "", md, flags=re.M)                 # fenced-div markers
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", md)                # images
    md = re.sub(r"\{width=\"[^\"]*\"[^}]*\}", "", md)
    md = _strip_common(md)
    # collapse runs of spaces, but keep the indent of nested list items
    md = re.sub(r"(?m)^[ \t]{2,}(?!(?:\d+\.|[a-z]\.|-)\s)(?=\S)", " ", md)
    md = re.sub(r"(?<=\S)[ \t]{2,}", " ", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def clean_html(h: str) -> str:
    h = re.sub(r"<figure[^>]*>.*?</figure>", "", h, flags=re.S)   # drop image figures
    h = re.sub(r"<img[^>]*>", "", h)
    h = re.sub(r'\s(id|data-reference[a-z-]*|reference-type)="[^"]*"', "", h)
    h = re.sub(r'<a href="#[^"]*"[^>]*>\s*\[[^\]]*\]\s*</a>', "", h)  # dangling label links -> drop
    h = re.sub(r'<a href="#[^"]*"[^>]*>(.*?)</a>', r"\1", h, flags=re.S)  # internal links -> text
    h = _strip_common(h)
    return h.strip() + "\n"


def words(t: str) -> set[str]:
    return set(re.findall(r"[a-z]{4,}", t.lower()))


def pdf_text(pdf: Path) -> str:
    doc = fitz.open(pdf)
    try:
        return "\n".join(p.get_text("text") for p in doc)
    finally:
        doc.close()


def _normalize_bib(src: Path, dst: Path) -> Path:
    """Copy of a .bib with "A And B" in author/editor fields made "A and B".

    BibTeX splits names on "and" in any case; pandoc only on lowercase, so
    "Bordalo, Pedro And Gennaioli, Nicola" would cite as "Bordalo 2018".
    """
    text = src.read_text(errors="ignore")
    fixed = re.sub(r"(?im)^(\s*(?:author|editor)\s*=\s*)(.*)$",
                   lambda m: m.group(1) + re.sub(r"\s+AND\s+|\s+And\s+", " and ", m.group(2)), text)
    if fixed == text:
        return src
    dst.write_text(fixed)
    return dst


def convert(paper: dict) -> dict:
    slug = paper["slug"]
    texdir = SOURCES / paper["tex_dir"]
    main = paper["tex_main"]
    # Find .bib files in the manuscript dir and up to 3 parent levels.
    bibs, seen_names, d = [], set(), texdir
    for _ in range(4):
        for b in sorted(d.glob("*.bib")):
            if b.name not in seen_names and "__MACOSX" not in str(b):
                seen_names.add(b.name)
                bibs.append(b)
        d = d.parent
    # Supplementary bib for citations missing from the uploaded .bib, built from
    # the PDF by gen_supplement_bib.py (committed, hand-editable). Listed first:
    # on a duplicate key pandoc keeps the later entry, so the uploaded .bib wins.
    supp = ROOT / "bib_supplements" / f"{slug}.bib"
    if supp.exists():
        bibs.insert(0, supp)

    with tempfile.TemporaryDirectory() as tmp:
        cite = ["--citeproc"] if bibs else []
        for i, b in enumerate(bibs):
            cite += ["--bibliography", str(_normalize_bib(b, Path(tmp) / f"{i}_{b.name}"))]
        md = clean_md(pandoc(main, texdir, "markdown", cite))
        html = clean_html(pandoc(main, texdir, "html5",
                                 ["--mathjax", "--shift-heading-level-by=1", *cite]))

    # Verify against the final PDF.
    pw = words(pdf_text(ROOT / paper["pdf"]))
    mw = words(md)
    overlap = len(pw & mw) / max(1, len(pw))

    # [@key] (no citeproc) or **key?** (citeproc: key missing from every .bib)
    raw_cites = len(re.findall(r"\[@[A-Za-z]|\*\*[A-Za-z][A-Za-z0-9:_-]+\?\*\*", md))
    CONTENT.mkdir(exist_ok=True)
    (CONTENT / f"{slug}.md").write_text(md)
    (CONTENT / f"{slug}.html").write_text(html)
    return {"slug": slug, "overlap": overlap, "md_chars": len(md),
            "bib": len(bibs), "raw_cites": raw_cites}


def main():
    data = yaml.safe_load((ROOT / "papers.yaml").read_text())
    want = set(sys.argv[1:])
    papers = [p for p in data["papers"]
              if p.get("tex_main") and (not want or p["slug"] in want)]
    print(f"{'slug':38s} {'overlap':>8s} {'md_chars':>9s} {'bibs':>5s} {'rawcite':>8s}")
    bad = []
    for p in papers:
        try:
            r = convert(p)
        except Exception as e:
            print(f"{p['slug']:38s}  ERROR: {str(e).splitlines()[0][:80]}")
            bad.append(p["slug"])
            continue
        flag = "  OK" if r["overlap"] >= MIN_OVERLAP else "  ** LOW OVERLAP **"
        print(f"{r['slug']:38s} {r['overlap']:8.2f} {r['md_chars']:9d} {r['bib']:5d} {r['raw_cites']:8d}{flag}")
        if r["overlap"] < MIN_OVERLAP:
            bad.append(r["slug"])
    if bad:
        print(f"\nNEEDS ATTENTION: {bad}")


if __name__ == "__main__":
    main()
