"""Convert Markdown presentation to PPTX (16:9, card-based design).

Usage:
    python md2pptx.py input.md [output.pptx] [--style NAME]

Parses slides in the format:
    ## Slide N. Title
    ```slide[:type]
    +-- ASCII art box --+
    | content           |
    +-------------------+
    ```
    __Comment:__ Speaker notes (may span multiple lines)

Slide types: title, section, content (default), two-columns.
Styles: modern (default), academic, dark, minimal -- see assets/styles.json.

What the converter does with the text inside the ASCII box
----------------------------------------------------------
title / section   First line = title, following lines = subtitle / motto.
                  Section slides are numbered automatically (01, 02, ...);
                  the last slide gets no number (closing slide).
content           First line = slide title. The rest is split into blocks that
                  are laid out as cards automatically:
                    * a plain line followed by "- " bullets (or ending in ":")
                      starts a card with that line as its heading;
                    * "- item" = bullet, "  - item" = sub-bullet;
                    * "Label: text" gets a bold label; **bold** and `code`
                      work inline;
                    * code: lines between two "~~~" lines, or lines starting
                      with "$ ", or lines wrapped in backticks; a line ending
                      in ":" right before code becomes the code card label;
                    * table: consecutive lines with " | " between cells;
                    * a short closing paragraph after the cards becomes a dark
                      call-out strip.
                  1 block -> full width, 2-3 -> columns, 4+ -> grid.
                  Font size is chosen automatically (22 -> 14 pt) so that the
                  content fits; a warning is printed if it cannot.
two-columns       Header + two columns separated by the middle "|"; every
                  column is parsed with the same rules as `content`.

Alignment markers (<<, >>, =) are honoured in content text; title and section
slides use the style's own left-aligned layout.

Requires: python-pptx (pip install python-pptx)
"""

import json
import math
import re
import sys
from pathlib import Path

try:
    from lxml import etree
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.oxml.ns import qn
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    from pptx.util import Inches, Pt
except ImportError:
    print("Error: python-pptx is required. Install with: pip install python-pptx")
    sys.exit(1)

STYLES_PATH = Path(__file__).resolve().parent.parent / "assets/styles.json"
DEFAULT_STYLE = "modern"
SLIDE_TYPE_PREFIX = "slide-type:"
DECO = "deco-"  # shapes with this name prefix are ignored by pptx2md.py

SLIDE_W, SLIDE_H = 13.333, 7.5
MARGIN = 0.6
CONTENT_W = SLIDE_W - 2 * MARGIN
TOP, BOTTOM = 1.65, 6.8
GAP = 0.25
SIZES = [22, 20, 18, 16, 14]
CHAR_W = 0.53   # average glyph width / font size (proportional fonts)
MONO_W = 0.56   # same for the monospace font

WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)
    print("Warning: " + msg)


# ---------------------------------------------------------------- styles ----

def _hex(c):
    return c.lstrip("#").upper()


def _blend(a, b, t):
    a, b = _hex(a), _hex(b)
    out = ""
    for i in (0, 2, 4):
        va, vb = int(a[i:i + 2], 16), int(b[i:i + 2], 16)
        out += "%02X" % round(va + (vb - va) * t)
    return out


def load_styles():
    with open(STYLES_PATH, encoding="utf-8") as f:
        return json.load(f)


def normalize_style(raw):
    """Fill in every key the renderer needs (also for legacy 3-key styles)."""
    st = dict(raw)
    st.setdefault("font", "Calibri")
    st.setdefault("mono", "Consolas")
    st.setdefault("title_mode", "dark")
    st.setdefault("content_mode", "light")
    if "light" not in st:  # legacy: background / foreground / font only
        bg, fg = st.get("background", "#FFFFFF"), st.get("foreground", "#000000")
        st["light"] = {"bg": bg, "text": fg, "muted": "#" + _blend(bg, fg, 0.55),
                       "surface": "#" + _blend(bg, fg, 0.06)}
        st["dark"] = {"bg": fg, "text": bg, "muted": "#" + _blend(fg, bg, 0.55),
                      "surface": "#" + _blend(fg, bg, 0.12)}
        st["code"] = {"bg": fg, "text": bg, "muted": "#" + _blend(fg, bg, 0.55)}
        st["title_mode"] = st["content_mode"] = "light"
    st.setdefault("accent", "#0FA37A")
    st.setdefault("accent2", "#F2A93B")
    st.setdefault("on_accent", "#FFFFFF")
    for k in ("light", "dark", "code"):
        st[k] = {kk: _hex(v) for kk, v in st[k].items()}
    for k in ("accent", "accent2", "on_accent"):
        st[k] = _hex(st[k])
    return st


def rgb(hexstr):
    return RGBColor.from_string(_hex(hexstr))


# ----------------------------------------------------------------- parse ----

def parse_markdown(filepath):
    """Parse the Markdown file into a list of slide dicts.

    Each slide dict has: number, title, type, slide_content, comment.
    The comment captures ALL lines after `__Comment:__` up to the next
    `## Slide` header or end of file, preserving internal newlines.
    """
    text = Path(filepath).read_text(encoding="utf-8-sig")

    header_re = re.compile(r"^##\s+Slide\s+(\d+)\.\s+(.+?)\s*$", re.MULTILINE)
    headers = list(header_re.finditer(text))
    if not headers:
        return []

    slides = []
    for i, h in enumerate(headers):
        number = h.group(1)
        title = h.group(2).strip()
        start = h.end()
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        chunk = text[start:end]

        fence_re = re.compile(
            r"^```slide(?::([\w-]+))?\s*\n(.*?)^```\s*$",
            re.MULTILINE | re.DOTALL,
        )
        fence = fence_re.search(chunk)
        if fence:
            slide_type = fence.group(1) or "content"
            content = fence.group(2).strip("\r\n")
        else:
            slide_type = "content"
            content = ""

        line_count = len(content.splitlines())
        if line_count != 15:
            print(f"Warning: Slide {number} has {line_count} lines instead of 15.")

        comment = ""
        cidx = chunk.find("__Comment")
        if cidx != -1:
            colon = chunk.find(":", cidx)
            if colon != -1:
                comment = re.sub(r"^[\s_]+", "", chunk[colon + 1:]).strip()

        slides.append({"number": number, "title": title, "type": slide_type,
                       "slide_content": content, "comment": comment})
    return slides


def _is_border(s):
    s = s.strip()
    return bool(s) and set(s) <= set("+-|")


def _clean_line(line):
    """Strip box borders and alignment markers from one ASCII line.

    Returns (text, alignment) or None for empty / border-only lines. Border
    pipes are stripped repeatedly so nested boxes collapse to their content.
    """
    s = line.strip()
    if not s or _is_border(s):
        return None
    changed = True
    while changed:
        changed = False
        if s.startswith("|"):
            s = s[1:].strip()
            changed = True
        if s.endswith("|"):
            s = s[:-1].strip()
            changed = True
        if not s or _is_border(s):
            return None
    align = PP_ALIGN.LEFT
    if s.startswith("<<"):
        s = s[2:].strip()
    elif s.startswith(">>"):
        align = PP_ALIGN.RIGHT
        s = s[2:].strip()
    elif s.startswith("="):
        align = PP_ALIGN.CENTER
        s = s[1:].strip()
    return s, align


def extract_text_lines(ascii_content):
    result = []
    for line in ascii_content.splitlines():
        cleaned = _clean_line(line)
        if cleaned:
            result.append(cleaned)
    return result


def _inner(line):
    """Return the text inside a box row, keeping its indentation."""
    s = line.rstrip()
    if s.startswith("|"):
        s = s[1:]
    if s.startswith(" "):
        s = s[1:]
    s = s.rstrip()
    if s.endswith("|"):
        s = s[:-1].rstrip()
    return s


def raw_body_lines(ascii_content):
    """Rows of a single-column box as indentation-preserving strings."""
    rows = []
    for line in ascii_content.splitlines():
        if _is_border(line):
            continue
        rows.append(_inner(line) if line.strip() else "")
    return rows


def extract_two_columns(ascii_content):
    """Split a two-column box into (header_lines, left_raw, right_raw)."""
    lines = ascii_content.splitlines()
    split_idx = None
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("+") and s.endswith("+") and s.count("+") >= 3:
            split_idx = i
            break
    if split_idx is None:
        return [], raw_body_lines(ascii_content), []

    header = extract_text_lines("\n".join(lines[:split_idx]))
    left, right = [], []
    for line in lines[split_idx + 1:]:
        s = line.rstrip()
        if not s.strip() or _is_border(s) or (s.strip().startswith("+") and s.strip().endswith("+")):
            continue
        pipes = [i for i, ch in enumerate(s) if ch == "|"]
        if len(pipes) < 2:
            continue
        mid = len(s) // 2
        best = min(pipes, key=lambda i: abs(i - mid))
        left.append(_inner(s[:best]))
        right.append(_inner("|" + s[best + 1:]))
    return header, left, right


_BUL = re.compile(r"^(\s*)([-*\u2022])\s+(.*)$")
_LABEL = re.compile(r"^([^:*`]{1,32}?):\s+(\S.*)$")
_SEP_CELL = re.compile(r"^:?-{2,}:?$")
_NUM = re.compile(r"^(\s*)(\d{1,2})[.)]\s+(.*)$")


def _align_split(s):
    if s.startswith("<<"):
        return s[2:].strip(), PP_ALIGN.LEFT
    if s.startswith(">>"):
        return s[2:].strip(), PP_ALIGN.RIGHT
    if s.startswith("=") and not s.startswith("=="):
        return s[1:].strip(), PP_ALIGN.CENTER
    return s, PP_ALIGN.LEFT


def _is_code_line(s):
    return s.startswith("$ ") or (len(s) > 2 and s.startswith("`") and s.endswith("`")
                                  and s.count("`") == 2)


def _code_text(s):
    return s[1:-1] if (s.startswith("`") and s.endswith("`")) else s


def _dedent(lines):
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    ind = min((len(l) - len(l.lstrip(" ")) for l in lines if l.strip()), default=0)
    return [l[ind:] for l in lines]


def parse_blocks(rows):
    """Turn indentation-preserving rows into a list of blocks.

    Block kinds: text (items of head / bullet / para), code, table.
    """
    blocks = []
    state = {"cur": None}
    pending_label = None
    n = len(rows)

    def next_idx(i):
        j = i + 1
        while j < n and not rows[j].strip():
            j += 1
        return j

    def flush():
        cur = state["cur"]
        if cur and cur["items"]:
            blocks.append(cur)
        state["cur"] = None

    i = 0
    while i < n:
        raw = rows[i]
        s = raw.strip()
        if not s:
            i += 1
            continue

        if s.startswith("~~~"):  # fenced code
            j = i + 1
            code = []
            while j < n and not rows[j].strip().startswith("~~~"):
                code.append(rows[j])
                j += 1
            flush()
            blocks.append({"kind": "code", "lines": _dedent(code), "label": pending_label})
            pending_label = None
            i = j + 1
            continue

        if _is_code_line(s):  # one-liner code
            code = []
            j = i
            while j < n and rows[j].strip() and _is_code_line(rows[j].strip()):
                code.append(_code_text(rows[j].strip()))
                j += 1
            flush()
            blocks.append({"kind": "code", "lines": code, "label": pending_label})
            pending_label = None
            i = j
            continue

        if " | " in s and not _BUL.match(raw):  # table
            j = i
            trows = []
            while j < n and rows[j].strip() and " | " in rows[j]:
                cells = [c.strip() for c in rows[j].strip().strip("|").split("|")]
                if not all(_SEP_CELL.match(c) for c in cells):
                    trows.append(cells)
                j += 1
            if len(trows) >= 2 and len(trows[0]) >= 2:
                flush()
                blocks.append({"kind": "table", "rows": trows})
                i = j
                continue

        cur = state["cur"]
        if (cur and cur["items"] and i > 0 and rows[i - 1].strip()
                and raw.startswith("  ") and not _BUL.match(raw) and not _NUM.match(raw)):
            k, t, lv, al = cur["items"][-1]  # soft-wrapped continuation line
            cur["items"][-1] = (k, t + " " + s, lv, al)
            i += 1
            continue

        mn = _NUM.match(raw)
        if mn:
            text, align = _align_split(mn.group(3).strip())
            if state["cur"] is None:
                state["cur"] = {"kind": "text", "items": []}
            state["cur"]["items"].append(("num", text, int(mn.group(2)), align))
            i += 1
            continue

        m = _BUL.match(raw)
        if m:
            level = 1 if len(m.group(1)) >= 2 else 0
            text, align = _align_split(m.group(3).strip())
            if state["cur"] is None:
                state["cur"] = {"kind": "text", "items": []}
            state["cur"]["items"].append(("bullet", text, level, align))
            i += 1
            continue

        text, align = _align_split(s)
        nxt = next_idx(i)
        nxt_s = rows[nxt].strip() if nxt < n else ""
        if nxt_s and (nxt_s.startswith("~~~") or _is_code_line(nxt_s)):
            flush()
            pending_label = text.rstrip(":").strip()
        elif (nxt_s and (_BUL.match(rows[nxt]) or _NUM.match(rows[nxt]))) or text.endswith(":"):
            flush()
            state["cur"] = {"kind": "text",
                            "items": [("head", text.rstrip(":").strip(), 0, align)]}
        else:
            cur = state["cur"]
            if cur is not None and any(it[0] in ("bullet", "num") for it in cur["items"]):
                flush()
            if state["cur"] is None:
                state["cur"] = {"kind": "text", "items": []}
            state["cur"]["items"].append(("para", text, 0, align))
        i += 1
    flush()
    return blocks


# ------------------------------------------------------------ text engine ----

def parse_inline(text, auto_label=False):
    """Return [(text, fmt)] for **bold**, `code` and an optional bold "Label:"."""
    segs = []
    if auto_label and "**" not in text and "`" not in text:
        m = _LABEL.match(text)
        if m and len(m.group(1).split()) <= 4:
            segs.append((m.group(1) + ":", {"bold": True, "label": True}))
            text = " " + m.group(2)
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            segs.append((part[2:-2], {"bold": True}))
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            segs.append((part[1:-1], {"mono": True}))
        else:
            segs.append((part, {}))
    return segs


def plain_len(text):
    return sum(len(t) for t, _ in parse_inline(text, auto_label=True))


def _lines_needed(chars, width_in, size, factor=CHAR_W):
    per_line = max(1.0, width_in / (size * factor / 72.0))
    return max(1, int(math.ceil(chars / per_line)))


def text_block_need(block, size, width):
    """Estimated height (inches) of a text card at a given font size."""
    usable = width - 0.8
    h = 0.55
    gap = max(6, size * 0.5) / 72.0
    for kind, text, level, _ in block["items"]:
        lvl = level if kind == "bullet" else 0
        sz = size + 2 if kind == "head" else (size - 1 if lvl else size)
        w = usable - ((0.3 + 0.3 * lvl) if kind == "bullet" else 0.4 if kind == "num" else 0)
        factor = CHAR_W * (1.06 if kind == "head" else 1)
        h += _lines_needed(plain_len(text), w, sz, factor) * sz * 1.2 / 72.0
        h += gap + (0.03 if kind == "head" else 0)
    return h


def code_font(block, size, width):
    usable = width - 0.7
    longest = max((len(l.replace("\t", "    ")) for l in block["lines"]), default=1)
    cs = max(11, min(18, size - 2))
    while cs > 11 and longest * MONO_W * cs / 72.0 > usable:
        cs -= 1
    return cs


def code_block_need(block, size, width):
    cs = code_font(block, size, width)
    h = 0.6 + len(block["lines"]) * cs * 1.32 / 72.0
    if block.get("label"):
        h += 0.45
    return h


def table_need(block, size):
    sz = min(size, 20)
    return len(block["rows"]) * (sz * 1.7 / 72.0 + 0.1)


def block_need(block, size, width):
    if block["kind"] == "text":
        return text_block_need(block, size, width)
    if block["kind"] == "code":
        return code_block_need(block, size, width)
    return table_need(block, size)


# --------------------------------------------------------- shape helpers ----

def add_box(slide, x, y, w, h, fill, name=DECO + "card", radius=0.12, shape=None):
    shp = slide.shapes.add_shape(shape or MSO_SHAPE.ROUNDED_RECTANGLE,
                                 Inches(x), Inches(y), Inches(w), Inches(h))
    if shape is None:
        shp.adjustments[0] = min(0.5, radius / max(0.01, min(w, h)))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = rgb(fill)
    shp.line.fill.background()
    shp.shadow.inherit = False
    style_el = shp._element.find(qn("p:style"))
    if style_el is not None:
        shp._element.remove(style_el)
    shp.name = name
    return shp


def add_textbox(slide, x, y, w, h, name, anchor=MSO_ANCHOR.TOP, wrap=True):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tb.name = name
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    return tb, tf


def style_run(run, font, size, color, bold=False, italic=False):
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = rgb(color)


def set_bullet(p, color, indent_in, level=0, char="\u2022"):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(int(Inches(indent_in + 0.3 * level))))
    pPr.set("indent", str(-int(Inches(indent_in))))
    for tag in ("a:buClr", "a:buFont", "a:buChar", "a:buNone"):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    clr = etree.SubElement(pPr, qn("a:buClr"))
    etree.SubElement(clr, qn("a:srgbClr")).set("val", color)
    etree.SubElement(pPr, qn("a:buFont")).set("typeface", "Arial")
    etree.SubElement(pPr, qn("a:buChar")).set("char", char)


def set_number(p, color, indent_in, start):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(int(Inches(indent_in))))
    pPr.set("indent", str(-int(Inches(indent_in))))
    clr = etree.SubElement(pPr, qn("a:buClr"))
    etree.SubElement(clr, qn("a:srgbClr")).set("val", color)
    num = etree.SubElement(pPr, qn("a:buAutoNum"))
    num.set("type", "arabicPeriod")
    num.set("startAt", str(start))


def add_runs(p, text, st, size, color, accent=None, bold=False, auto_label=False):
    for seg, fmt in parse_inline(text, auto_label):
        r = p.add_run()
        r.text = seg
        font = st["mono"] if fmt.get("mono") else st["font"]
        c = accent if (fmt.get("label") and accent) else color
        style_run(r, font, size * (0.92 if fmt.get("mono") else 1), c,
                  bold=bold or fmt.get("bold", False))


def fill_text_block(tf, block, st, size, color, accent):
    gap = max(6, size * 0.5)
    first = True
    for kind, text, level, align in block["items"]:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        p.space_after = Pt(gap + (2 if kind == "head" else 0))
        if kind == "head":
            add_runs(p, text, st, size + 2, color, bold=True)
        elif kind == "bullet":
            add_runs(p, text, st, size - (1 if level else 0), color, auto_label=True)
            set_bullet(p, accent, 0.3, level)
        elif kind == "num":
            add_runs(p, text, st, size, color, auto_label=True)
            set_number(p, accent, 0.4, level)
        else:
            add_runs(p, text, st, size, color, accent=accent, auto_label=True)


# ------------------------------------------------------------ code colours ----

_TOK = re.compile(
    r"(?P<cm>(?:#|//).*$)"
    r"|(?P<str>\"[^\"]*\"|'[^']*')"
    r"|(?P<pr>^\$ )"
    r"|(?P<key>^\s*(?:-\s+)?[A-Za-z_][\w.\-]*(?=\s*[:=]))"
)


def code_segments(line):
    out, last = [], 0
    for m in _TOK.finditer(line):
        if m.start() > last:
            out.append((line[last:m.start()], None))
        out.append((m.group(0), m.lastgroup))
        last = m.end()
    if last < len(line):
        out.append((line[last:], None))
    return out or [(" ", None)]


def fill_code(tf, lines, st, size):
    code = st["code"]
    first = True
    for line in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(2)
        p.line_spacing = 1.08
        for seg, kind in code_segments(line.replace("\t", "    ")):
            r = p.add_run()
            r.text = seg
            color, bold = code["text"], False
            if kind == "cm":
                color = code["muted"]
            elif kind == "str":
                color = st["accent2"]
            elif kind == "key":
                color = st["accent"]
            elif kind == "pr":
                color, bold = st["accent"], True
            style_run(r, st["mono"], size, color, bold=bold)


# ---------------------------------------------------------- block renderers ----

def render_text(slide, x, y, w, h, block, st, size, pal, callout=False):
    if callout:
        fill, color = st["code"]["bg"], st["code"]["text"]
    else:
        fill, color = pal["surface"], pal["text"]
    add_box(slide, x, y, w, h, fill)
    tb, tf = add_textbox(slide, x + 0.4, y + 0.28, w - 0.8, h - 0.45, "text",
                         anchor=MSO_ANCHOR.MIDDLE if callout else MSO_ANCHOR.TOP)
    fill_text_block(tf, block, st, size, color, st["accent"])


def render_code(slide, x, y, w, h, block, st, size):
    code = st["code"]
    add_box(slide, x, y, w, h, code["bg"])
    ty = y + 0.3
    if block.get("label"):
        tb, tf = add_textbox(slide, x + 0.35, y + 0.22, w - 0.7, 0.3, "code-label")
        r = tf.paragraphs[0].add_run()
        r.text = block["label"]
        style_run(r, st["font"], 13, code["muted"], bold=True)
        ty = y + 0.75
    cs = code_font(block, size, w)
    avail = h - (ty - y) - 0.15
    need = len(block["lines"]) * cs * 1.32 / 72.0
    if need > avail + 0.02:
        warn("code block does not fit its card and may be clipped")
    tb, tf = add_textbox(slide, x + 0.35, ty, w - 0.7, avail, "code")
    fill_code(tf, block["lines"], st, cs)


def _cell_border(cell, color, width_pt=0.75):
    tcPr = cell._tc.get_or_add_tcPr()
    ln = etree.SubElement(tcPr, qn("a:lnB"))
    ln.set("w", str(int(Pt(width_pt))))
    ln.set("cap", "flat")
    ln.set("cmpd", "sng")
    ln.set("algn", "ctr")
    sf = etree.SubElement(ln, qn("a:solidFill"))
    etree.SubElement(sf, qn("a:srgbClr")).set("val", color)
    etree.SubElement(ln, qn("a:prstDash")).set("val", "solid")


def render_table(slide, x, y, w, h, block, st, size, pal):
    rows = block["rows"]
    ncols = max(len(r) for r in rows)
    sz = min(size, 20)
    gf = slide.shapes.add_table(len(rows), ncols, Inches(x), Inches(y), Inches(w), Inches(h))
    gf.name = "table"
    tbl = gf.table
    tbl.first_row = False
    tbl.horz_banding = False
    sid = tbl._tbl.tblPr.find(qn("a:tableStyleId"))
    if sid is None:
        sid = etree.SubElement(tbl._tbl.tblPr, qn("a:tableStyleId"))
    sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # No Style, No Grid
    first_w = max(w / ncols * 1.25, 1.0) if ncols > 2 else w / ncols
    other = (w - first_w) / max(1, ncols - 1)
    for ci in range(ncols):
        tbl.columns[ci].width = Inches(first_w if ci == 0 else other)
    rh = h / len(rows)
    border = _blend(pal["bg"], pal["text"], 0.15)
    for ri, row in enumerate(rows):
        tbl.rows[ri].height = Inches(rh)
        for ci in range(ncols):
            cell = tbl.cell(ri, ci)
            text = row[ci] if ci < len(row) else ""
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = cell.margin_right = Inches(0.15)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            _cell_border(cell, border)
            cell.fill.solid()
            if ri == 0:
                cell.fill.fore_color.rgb = rgb(st["code"]["bg"])
                color, bold = st["code"]["text"], True
            else:
                cell.fill.fore_color.rgb = rgb(pal["surface"] if ri % 2 == 1 else pal["bg"])
                color, bold = pal["text"], ci == 0
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            for seg, fmt in parse_inline(text):
                r = p.add_run()
                r.text = seg
                style_run(r, st["mono"] if fmt.get("mono") else st["font"], sz, color,
                          bold=bold or fmt.get("bold", False))


# ------------------------------------------------------------ band layout ----

def arrange(blocks):
    """Distribute blocks over columns: 1 -> 1 col, 2 -> 2, 3 -> 3, 4+ -> grid."""
    n = len(blocks)
    if n == 0:
        return []
    if n <= 3:
        return [[b] for b in blocks]
    ncols = 2 if n == 4 else 3
    cols = [[] for _ in range(ncols)]
    for i, b in enumerate(blocks):
        cols[i % ncols].append(b)
    return cols


def make_bands(blocks, callout_idx=None):
    """Group blocks into horizontal bands; tables and call-outs span the width."""
    bands, run = [], []

    def flush():
        if run:
            bands.append({"cols": arrange(run), "callout": False, "strip": False})
            del run[:]

    for i, b in enumerate(blocks):
        strip = b["kind"] == "code" and len(b["lines"]) <= 2
        if b["kind"] == "table" or i == callout_idx or strip:
            flush()
            bands.append({"cols": [[b]], "callout": i == callout_idx, "strip": strip})
        else:
            run.append(b)
    flush()
    return bands


def col_width(ncols):
    return (CONTENT_W - GAP * (ncols - 1)) / ncols


def band_need(band, size):
    w = col_width(len(band["cols"]))
    need = 0
    for col in band["cols"]:
        h = sum(block_need(b, size, w) for b in col) + GAP * 0.8 * (len(col) - 1)
        need = max(need, h)
    if band["callout"]:
        need = max(0.9, need - 0.1)
    if band["strip"]:
        need = max(1.2, need)
    return need


def solve_layout(bands):
    avail = BOTTOM - TOP
    for size in SIZES:
        needs = [band_need(b, size) for b in bands]
        if sum(needs) + GAP * (len(bands) - 1) <= avail:
            return size, needs
    size = SIZES[-1]
    needs = [band_need(b, size) for b in bands]
    warn("content may not fit on the slide at %d pt (needs %.1f in, have %.1f in)"
         % (size, sum(needs) + GAP * (len(bands) - 1), avail))
    return size, needs


def _is_table_band(b):
    return len(b["cols"]) == 1 and b["cols"][0][0]["kind"] == "table"


def distribute(bands, needs):
    """Return band heights that use the free space sensibly."""
    avail = BOTTOM - TOP
    gaps = GAP * (len(bands) - 1)
    heights = list(needs)
    spare = avail - sum(needs) - gaps
    if spare <= 0:
        scale = (avail - gaps) / max(0.1, sum(needs))
        return [h * min(1.0, scale) for h in heights]
    growable = [i for i, b in enumerate(bands)
                if not b["callout"] and not b["strip"] and not _is_table_band(b)]
    if not growable:
        return heights
    if len(bands) == 1:
        heights[0] = min(avail, max(needs[0] * 1.6, avail * 0.62))
        return heights
    tot = sum(needs[i] for i in growable)
    for i in growable:
        heights[i] = min(needs[i] * 1.6, needs[i] + spare * needs[i] / tot)
    return heights


def render_bands(slide, bands, st, size, needs, pal):
    heights = distribute(bands, needs)
    y = TOP
    for band, bh in zip(bands, heights):
        ncols = len(band["cols"])
        w = col_width(ncols)
        for ci, col in enumerate(band["cols"]):
            x = MARGIN + ci * (w + GAP)
            col_needs = [block_need(b, size, w) for b in col]
            usable = bh - GAP * 0.8 * (len(col) - 1)
            cy = y
            for b, nd in zip(col, col_needs):
                bhh = usable * nd / sum(col_needs)
                if b["kind"] == "text":
                    render_text(slide, x, cy, w, bhh, b, st, size, pal, callout=band["callout"])
                elif b["kind"] == "code":
                    render_code(slide, x, cy, w, bhh, b, st, size)
                else:
                    render_table(slide, x, cy, w, bhh, b, st, size, pal)
                cy += bhh + GAP * 0.8
        y += bh + GAP


# --------------------------------------------------------------- slide parts ----

def apply_background(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(color)


def tag_slide_type(slide, slide_type):
    """Store the slide type on the first shape's name so `pptx2md.py` can recover it."""
    shapes = list(slide.shapes)
    if shapes:
        shapes[0].name = f"{SLIDE_TYPE_PREFIX}{slide_type}"
    else:
        marker = slide.shapes.add_textbox(Inches(-100), Inches(-100), Inches(1), Inches(1))
        marker.name = f"{SLIDE_TYPE_PREFIX}{slide_type}"


def add_footer(slide, st, pal, deck_title, number):
    tb, tf = add_textbox(slide, MARGIN, 7.0, 8.0, 0.3, DECO + "footer", anchor=MSO_ANCHOR.MIDDLE)
    r = tf.paragraphs[0].add_run()
    r.text = deck_title
    style_run(r, st["font"], 11, pal["muted"])
    tb, tf = add_textbox(slide, SLIDE_W - MARGIN - 1.0, 7.0, 1.0, 0.3, DECO + "number",
                         anchor=MSO_ANCHOR.MIDDLE)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    fld = etree.SubElement(p._p, qn("a:fld"))
    fld.set("id", "{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}")
    fld.set("type", "slidenum")
    rpr = etree.SubElement(fld, qn("a:rPr"))
    rpr.set("lang", "en-US")
    rpr.set("sz", "1100")
    sf = etree.SubElement(rpr, qn("a:solidFill"))
    etree.SubElement(sf, qn("a:srgbClr")).set("val", pal["muted"])
    etree.SubElement(rpr, qn("a:latin")).set("typeface", st["font"])
    etree.SubElement(fld, qn("a:t")).text = str(number)


def title_size(text, big, mid, small, tiny):
    n = len(text)
    return big if n <= 24 else mid if n <= 40 else small if n <= 70 else tiny


def build_title(slide, lines, st, pal):
    apply_background(slide, pal["bg"])
    if not lines:
        return
    main, rest = lines[0][0], [l[0] for l in lines[1:]]
    sz = title_size(main, 54, 46, 38, 32)
    tb, tf = add_textbox(slide, 0.9, 1.6, 6.7, 2.8, "title", anchor=MSO_ANCHOR.BOTTOM)
    r = tf.paragraphs[0].add_run()
    r.text = main
    style_run(r, st["font"], sz, pal["text"], bold=True)
    if rest:
        tb, tf = add_textbox(slide, 0.9, 4.65, 6.7, 1.6, "subtitle")
        for i, line in enumerate(rest):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(8)
            add_runs(p, line, st, 22 if i == 0 else 18,
                     pal["text"] if i == 0 else pal["muted"], bold=(i == 0))
    # decorative "window" card made of native shapes
    card_fill = st["code"]["bg"] if pal["bg"] == st["dark"]["bg"] else pal["surface"]
    add_box(slide, 8.0, 1.9, 4.7, 3.7, card_fill, DECO + "window")
    for i, c in enumerate(("F87171", "FBBF24", st["accent"])):
        add_box(slide, 8.35 + i * 0.32, 2.2, 0.18, 0.18, c, DECO + "dot", shape=MSO_SHAPE.OVAL)
    bars = ((3.1, st["accent"]), (2.3, pal["muted"]), (3.6, pal["muted"]),
            (1.7, st["accent2"]), (2.8, pal["muted"]))
    for i, (bw, c) in enumerate(bars):
        add_box(slide, 8.35, 2.95 + i * 0.48, bw, 0.17, c, DECO + "bar", radius=0.08)


def build_section(slide, lines, st, pal, number):
    apply_background(slide, pal["bg"])
    if not lines:
        return
    main, rest = lines[0][0], [l[0] for l in lines[1:]]
    if number:
        tb, tf = add_textbox(slide, 0.9, 1.1, 6.5, 2.4, DECO + "section-number",
                             anchor=MSO_ANCHOR.MIDDLE)
        r = tf.paragraphs[0].add_run()
        r.text = "%02d" % number
        style_run(r, st["mono"], 140, st["accent"], bold=True)
    sz = title_size(main, 44, 40, 34, 30)
    tb, tf = add_textbox(slide, 0.9, 3.6, 7.0, 1.6, "title", anchor=MSO_ANCHOR.BOTTOM)
    r = tf.paragraphs[0].add_run()
    r.text = main
    style_run(r, st["font"], sz, pal["text"], bold=True)
    if rest:
        tb, tf = add_textbox(slide, 0.9, 5.35, 7.0, 1.2, "subtitle")
        for i, line in enumerate(rest):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            add_runs(p, line, st, 22, pal["muted"])
    ring_bg = st["code"]["bg"] if pal["bg"] == st["dark"]["bg"] else pal["surface"]
    add_box(slide, 8.3, 1.35, 4.4, 4.4, ring_bg, DECO + "circle", shape=MSO_SHAPE.OVAL)
    ring = add_box(slide, 9.3, 2.35, 2.4, 2.4, None, DECO + "ring", shape=MSO_SHAPE.OVAL)
    ring.line.color.rgb = rgb(st["accent"])
    ring.line.width = Pt(5)
    add_box(slide, 10.28, 3.33, 0.44, 0.44, st["accent"], DECO + "dot", shape=MSO_SHAPE.OVAL)


def build_title_text(slide, text, st, pal):
    sz = 36 if len(text) <= 42 else 32 if len(text) <= 56 else 28
    tb, tf = add_textbox(slide, MARGIN, 0.4, CONTENT_W, 0.95, "title", anchor=MSO_ANCHOR.MIDDLE)
    r = tf.paragraphs[0].add_run()
    r.text = text
    style_run(r, st["font"], sz, pal["text"], bold=True)


def build_content(slide, slide_data, st, pal):
    apply_background(slide, pal["bg"])
    rows = raw_body_lines(slide_data["slide_content"])
    title = None
    for i, r in enumerate(rows):
        if r.strip():
            title = _align_split(r.strip())[0]
            rows = rows[i + 1:]
            break
    if title is None:
        return
    build_title_text(slide, title, st, pal)
    blocks = parse_blocks(rows)
    if not blocks:
        return
    callout = None
    last = blocks[-1]
    if (len(blocks) >= 2 and last["kind"] == "text"
            and all(it[0] == "para" for it in last["items"])
            and sum(len(it[1]) for it in last["items"]) <= 160):
        callout = len(blocks) - 1
    bands = make_bands(blocks, callout)
    size, needs = solve_layout(bands)
    render_bands(slide, bands, st, size, needs, pal)


def build_two_columns(slide, slide_data, st, pal):
    apply_background(slide, pal["bg"])
    header, left, right = extract_two_columns(slide_data["slide_content"])
    if header:
        build_title_text(slide, header[0][0], st, pal)
    cols = [c for c in (parse_blocks(left), parse_blocks(right)) if c]
    if not cols:
        return
    bands = [{"cols": cols, "callout": False, "strip": False}]
    size, needs = solve_layout(bands)
    render_bands(slide, bands, st, size, needs, pal)


def add_slide(prs, slide_data, st, ctx):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout
    stype = slide_data["type"]
    content = slide_data["slide_content"]
    title_pal = st[st["title_mode"]]
    body_pal = st[st["content_mode"]]

    if stype == "title":
        build_title(slide, extract_text_lines(content), st, title_pal)
    elif stype == "section":
        number = None
        if ctx["index"] != ctx["total"]:  # the last slide is the closing slide
            ctx["sections"] += 1
            number = ctx["sections"]
        build_section(slide, extract_text_lines(content), st, title_pal, number)
    elif stype == "two-columns":
        build_two_columns(slide, slide_data, st, body_pal)
        add_footer(slide, st, body_pal, ctx["deck_title"], ctx["index"])
    else:
        build_content(slide, slide_data, st, body_pal)
        add_footer(slide, st, body_pal, ctx["deck_title"], ctx["index"])

    tag_slide_type(slide, stype)

    comment = slide_data["comment"]
    if comment:
        slide.notes_slide.notes_text_frame.text = comment


def patch_theme(prs, st):
    """Write the style's colours and fonts into the deck theme (Design tab)."""
    try:
        part = prs.slide_master.part.part_related_by(RT.THEME)
        root = etree.fromstring(part.blob)
        ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
        light, dark = st["light"], st["dark"]
        colors = {"dk1": dark["bg"], "lt1": light["bg"], "dk2": st["code"]["bg"],
                  "lt2": light["surface"], "accent1": st["accent"], "accent2": st["accent2"],
                  "accent3": "E5484D", "accent4": "7B61D6", "accent5": "4DA3F5",
                  "accent6": light["muted"], "hlink": st["accent"], "folHlink": light["muted"]}
        scheme = root.find(".//a:clrScheme", ns)
        for name, val in colors.items():
            el = scheme.find("a:" + name, ns)
            if el is not None:
                for ch in list(el):
                    el.remove(ch)
                etree.SubElement(el, qn("a:srgbClr")).set("val", val)
        for tag in ("majorFont", "minorFont"):
            lat = root.find(".//a:%s/a:latin" % tag, ns)
            if lat is not None:
                lat.set("typeface", st["font"])
        part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8",
                                    standalone=True)
    except Exception as exc:  # theme patching is cosmetic; never fail the build
        print("Note: theme not patched (%s)" % exc)


def convert(md_path, pptx_path, style_name):
    styles = load_styles()
    if style_name not in styles:
        print(f"Error: unknown style '{style_name}'. Available: {', '.join(styles.keys())}")
        sys.exit(1)
    st = normalize_style(styles[style_name])

    slides = parse_markdown(md_path)
    if not slides:
        print(f"No slides found in {md_path}")
        sys.exit(1)

    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    patch_theme(prs, st)

    first = slides[0]
    deck_title = first["title"]
    if first["type"] == "title":
        t = extract_text_lines(first["slide_content"])
        if t:
            deck_title = t[0][0]
    ctx = {"deck_title": deck_title[:70], "sections": 0, "total": len(slides), "index": 0}

    for i, s in enumerate(slides, 1):
        ctx["index"] = i
        before = len(WARNINGS)
        add_slide(prs, s, st, ctx)
        for k in range(before, len(WARNINGS)):
            WARNINGS[k] = "slide %s: %s" % (s["number"], WARNINGS[k])

    prs.save(pptx_path)
    print(f"Converted {len(slides)} slides -> {pptx_path} (style: {style_name})")


if __name__ == "__main__":
    args = sys.argv[1:]
    style_name = DEFAULT_STYLE
    if "--style" in args:
        idx = args.index("--style")
        if idx + 1 >= len(args):
            print("Error: --style requires a value.")
            sys.exit(1)
        style_name = args[idx + 1]
        del args[idx: idx + 2]

    if not args:
        print(__doc__)
        sys.exit(1)

    md_path = Path(args[0])
    if not md_path.exists():
        print(f"File not found: {md_path}")
        sys.exit(1)

    pptx_path = Path(args[1]) if len(args) > 1 else md_path.with_suffix(".pptx")
    convert(md_path, pptx_path, style_name)
