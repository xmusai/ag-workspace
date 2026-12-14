#!/usr/bin/env python3
"""Turn a workspace markdown file (e.g. a research dossier) into a PDF in the AgroCheck style.

    python3 06-Operations/tools/md_to_pdf.py <input.md> [output.pdf] [--label "DRAFT – INTERNAL"]

Converts the markdown to HTML (headings, tables, lists, checkboxes, bold, italic, code,
code blocks, links, quotes), adds the AgroCheck header and Lato font from
04-Delivery/credit-reports/tools/assets/, and prints it with headless Google Chrome.
Needs only the Python standard library and Chrome.
"""
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "04-Delivery" / "credit-reports" / "tools" / "assets"
CHROME_PATHS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "chromium-browser",
    # Windows: Chrome, then Microsoft Edge (also Chromium, installed on every Windows PC)
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    str(Path.home() / "AppData/Local/Google/Chrome/Application/chrome.exe"),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "chrome", "msedge",
]

CSS = """
@font-face { font-family: Lato; src: url('{assets}/Lato-Regular.ttf'); }
@font-face { font-family: Lato; font-weight: bold; src: url('{assets}/Lato-Bold.ttf'); }
@page { size: A4; margin: 14mm 14mm 16mm 14mm; }
body { font-family: Lato, Helvetica, sans-serif; font-size: 9.5pt; color: #333; line-height: 1.4; margin: 0; }
.header { width: 100%; display: block; margin-bottom: 4mm; }
.label { display: inline-block; background: #FBD5D5; color: #3B1A1A; font-weight: bold;
         padding: 2px 8px; border-radius: 3px; font-size: 8.5pt; margin-bottom: 3mm; }
h1 { font-size: 17pt; margin: 0 0 3mm; color: #1F2937; }
h2 { font-size: 12.5pt; margin: 6mm 0 2mm; padding-bottom: 1mm; border-bottom: 1.5px solid #E5E7EB;
     color: #1F2937; page-break-after: avoid; }
h3 { font-size: 10.5pt; margin: 4mm 0 1.5mm; color: #1F2937; page-break-after: avoid; }
p { margin: 1.5mm 0; }
ul { margin: 1mm 0 1.5mm; padding-left: 5mm; }
li { margin: 0.6mm 0; }
li.task { list-style: none; margin-left: -4mm; }
table { border-collapse: collapse; width: 100%; margin: 2mm 0 3mm; font-size: 8.5pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th { background: #F3F4F6; text-align: left; font-weight: bold; }
th, td { border: 1px solid #E5E7EB; padding: 1.4mm 2mm; vertical-align: top; }
code { font-family: Menlo, monospace; font-size: 8pt; background: #F3F4F6; padding: 0 2px; border-radius: 2px; }
pre { font-family: Menlo, monospace; font-size: 7.5pt; background: #F3F4F6; padding: 2.5mm; border-radius: 3px;
      white-space: pre; overflow: hidden; page-break-inside: avoid; }
blockquote { margin: 2mm 0; padding: 1mm 3mm; border-left: 3px solid #F5C044; background: #FEF3D7; }
a { color: #1D4ED8; text-decoration: none; word-break: break-all; }
.footer { margin-top: 8mm; padding-top: 2mm; border-top: 1px solid #E5E7EB; font-size: 7.5pt; color: #6B7280; }
"""


def inline(text):
    """Inline markdown → HTML. Escapes first, then restores the markup."""
    codes = []

    def keep_code(m):
        codes.append(html.escape(m.group(1)))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", text)
    text = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"<i>\1</i>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", text)


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    return [c.strip().replace("\\|", "|") for c in cells]


def convert(md):
    lines = md.splitlines()
    out, i = [], 0
    list_depth = []  # indent levels of open <ul>

    def close_lists(to=0):
        while len(list_depth) > to:
            list_depth.pop()
            out.append("</ul>")

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            close_lists()
            block = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(html.escape(lines[i]))
                i += 1
            out.append("<pre>" + "\n".join(block) + "</pre>")
            i += 1
            continue
        if line.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            close_lists()
            head = split_row(line)
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>")
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = split_row(lines[i])
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>")
                i += 1
            out.append("</tbody></table>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m:
            close_lists()
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            i += 1
            continue
        m = re.match(r"^(\s*)[-*]\s+(.*)$", line)
        if m:
            indent = len(m.group(1))
            if not list_depth or indent > list_depth[-1]:
                list_depth.append(indent)
                out.append("<ul>")
            else:
                while list_depth and indent < list_depth[-1]:
                    list_depth.pop()
                    out.append("</ul>")
            item = m.group(2)
            task = re.match(r"^\[( |x|X)\]\s+(.*)$", item)
            if task:
                box = "☑" if task.group(1).lower() == "x" else "☐"
                out.append(f'<li class="task">{box} {inline(task.group(2))}</li>')
            else:
                out.append(f"<li>{inline(item)}</li>")
            i += 1
            continue
        if line.startswith(">"):
            close_lists()
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(inline(lines[i].lstrip("> ")))
                i += 1
            out.append("<blockquote>" + "<br>".join(quote) + "</blockquote>")
            continue
        if not line.strip():
            close_lists()
            i += 1
            continue
        if line.strip() == "---":
            close_lists()
            out.append("<hr>")
            i += 1
            continue
        close_lists()
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\s*[-*]\s|\||>|```)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    close_lists()
    return "\n".join(out)


def find_chrome():
    for c in CHROME_PATHS:
        if Path(c).exists() or shutil.which(c):
            return c
    sys.exit("Google Chrome (or Microsoft Edge on Windows) not found.")


def main():
    args = sys.argv[1:]
    label = "DRAFT – INTERNAL – CONFIDENTIAL"
    if "--label" in args:
        k = args.index("--label")
        label = args[k + 1]
        del args[k:k + 2]
    if not args:
        sys.exit(__doc__)
    src = Path(args[0]).resolve()
    dst = Path(args[1]).resolve() if len(args) > 1 else src.with_suffix(".pdf")
    body = convert(src.read_text(encoding="utf-8"))
    footer = (f"AgroCheck · {html.escape(src.name)} · Internal and confidential. "
              "Never share with a client without a team member's review.")
    page = (f"<!doctype html><html><head><meta charset='utf-8'><style>"
            f"{CSS.replace('{assets}', ASSETS.as_uri())}</style></head><body>"
            f"<img class='header' src='{(ASSETS / 'header.png').as_uri()}'>"
            + (f"<div class='label'>{html.escape(label)}</div>" if label else "")
            + body + f"<div class='footer'>{footer}</div></body></html>")
    with tempfile.TemporaryDirectory() as tmp:
        page_path = Path(tmp) / "page.html"
        page_path.write_text(page, encoding="utf-8")
        subprocess.run([find_chrome(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        "--allow-file-access-from-files", f"--print-to-pdf={dst}", page_path.as_uri()],
                       check=True, capture_output=True)
    print(dst)


if __name__ == "__main__":
    main()
