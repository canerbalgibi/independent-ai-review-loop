#!/usr/bin/env python3
"""Build the IRL article PDFs from the canonical Markdown sources.

The Markdown files are the single source of truth:
  publications/IRL-<LANG>.md               article text
  prompts/<lang>/0N-*.md                   prompts, inserted verbatim
  templates/<lang>/RELEASE_CHECKLIST.md    human release checklist
  assets/review-loop*.svg                  loop diagram

Usage:
  python3 tools/build_pdfs.py            build publications/IRL-TR.pdf and IRL-EN.pdf
  python3 tools/build_pdfs.py --check    verify the PDFs were built from the current sources

Requirements: Python 3.9+ (standard library only) and Google Chrome or Chromium
for headless printing. Set CHROME=/path/to/chrome if it is not found automatically.
Fonts (Inter, JetBrains Mono; SIL OFL 1.1) are bundled in tools/pdf/fonts.
"""
import hashlib
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
MANIFEST = ROOT / "publications" / "pdf-sources.sha256"

LANGS = {
    "tr": {
        "html_lang": "tr",
        "article": "publications/IRL-TR.md",
        "pdf": "publications/IRL-TR.pdf",
        "svg": "assets/review-loop-tr.svg",
        "header_right": "SAHA REHBERİ • V1.0.0",
        "footer_left": "VIBE CODING / BAĞIMSIZ KOD DENETİMİ",
        "cover_kicker": "VIBE CODING'İN EKSİK HALKASI",
        "cover_subtitle": "Bağımsız yapay zekâ kod denetimi için uygulanabilir bir iş akışı, dört hazır prompt ve gerçek geliştirme deneyimlerinden çıkarılan dersler.",
        "cover_label": "MAKALE + UYGULAMA REHBERİ",
        "cover_date": "Türkçe / Aralık 2026",
        "stages": ["HAZIRLIK", "DENETİM", "DÜZELTME", "DOĞRULAMA", "İNSAN KARARI"],
        "slogan": ["Yapay zekâ geliştirir. Yapay zekâ denetler.", "Kanıtlar karara yön verir. İnsan onaylar."],
        "prompt_label": "KOPYALANABİLİR PROMPT",
        "who": "Kime?",
        "output": "Çıktı",
        "source": "Bağlayıcı sürüm",
        "prompts": [
            ("Geliştirici oturumu", "AUDIT_HANDOFF.md"),
            ("Ayrı, kaynak koda erişebilen denetçi oturumu", "INDEPENDENT_AUDIT_REPORT.md"),
            ("Geliştirici oturumu, denetim raporuyla birlikte", "REMEDIATION_REPORT.md"),
            ("Denetçi oturumu, sabitlenmiş aday sürümle birlikte", "INDEPENDENT_VERIFICATION_REPORT.md"),
        ],
        "colophon_title": "Bu belge hakkında",
        "colophon": [
            "Bu PDF, repodaki Markdown kaynaklardan <code>tools/build_pdfs.py</code> ile üretildi. Promptların bağlayıcı sürümü <code>prompts/tr/</code> altındaki Markdown dosyalarıdır.",
            "İçerik yapay zekâ desteğiyle hazırlandı. Yayından önce insan incelemesine ve proje sahibinin onayına tabidir. Bu belge bir sertifika veya yayın onayı değildir.",
            "Lisans: MIT © 2026 Caner Bal.",
        ],
        "digest": "Kaynak özeti (SHA-256)",
    },
    "en": {
        "html_lang": "en",
        "article": "publications/IRL-EN.md",
        "pdf": "publications/IRL-EN.pdf",
        "svg": "assets/review-loop.svg",
        "header_right": "FIELD GUIDE • V1.0.0",
        "footer_left": "VIBE CODING / INDEPENDENT CODE REVIEW",
        "cover_kicker": "THE MISSING STEP IN VIBE CODING",
        "cover_subtitle": "A practical workflow for independent AI code review, four ready-to-use prompts and lessons from real development.",
        "cover_label": "ARTICLE + PRACTICE GUIDE",
        "cover_date": "English / December 2026",
        "stages": ["PREPARE", "AUDIT", "REMEDIATE", "VERIFY", "HUMAN DECISION"],
        "slogan": ["AI writes. AI reviews.", "Evidence informs. Humans approve."],
        "prompt_label": "COPY-READY PROMPT",
        "who": "For",
        "output": "Output",
        "source": "Canonical source",
        "prompts": [
            ("the developer session", "AUDIT_HANDOFF.md"),
            ("a separate reviewer session with authorized source access", "INDEPENDENT_AUDIT_REPORT.md"),
            ("the developer session, together with the audit report", "REMEDIATION_REPORT.md"),
            ("the reviewer session, together with the frozen candidate", "INDEPENDENT_VERIFICATION_REPORT.md"),
        ],
        "colophon_title": "About this document",
        "colophon": [
            "This PDF was generated from the repository's Markdown sources with <code>tools/build_pdfs.py</code>. The canonical prompts are the Markdown files in <code>prompts/en/</code>.",
            "The content was prepared with AI assistance. It is subject to human review and the maintainer's approval before publication. This document is not a certification or a release approval.",
            "License: MIT © 2026 Caner Bal.",
        ],
        "digest": "Source digest (SHA-256)",
    },
}

STATIC_INPUTS = ["tools/build_pdfs.py", "tools/pdf/style.css"] + sorted(
    str(p.relative_to(ROOT)) for p in (TOOLS / "pdf" / "fonts").glob("*.woff2"))


def sources_for(lang):
    cfg = LANGS[lang]
    prompts = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "prompts" / lang).glob("0*.md"))
    return [cfg["article"], cfg["svg"], f"templates/{lang}/RELEASE_CHECKLIST.md"] + prompts + STATIC_INPUTS


def sha256(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def digest(paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(p.encode() + b"\0" + bytes.fromhex(sha256(p)))
    return h.hexdigest()


# ---------------------------------------------------------------- Markdown subset
def inline(text):
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append("<code>" + html.escape(part[1:-1]) + "</code>")
            continue
        s = html.escape(part, quote=False)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)          # links: keep text only
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
        out.append(s)
    return "".join(out)


def svg_inline(md_path, src):
    svg = (md_path.parent / src).resolve().read_text(encoding="utf-8")
    return re.sub(r"<\?xml[^>]*\?>", "", svg).strip()


def md_to_html(text, md_path, hooks=None):
    hooks = hooks or {}
    lines = text.splitlines()
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        m = re.match(r"<!--\s*(.+?)\s*-->$", s)
        if m:
            key = m.group(1)
            if key == "pagebreak":
                out.append('<div class="pagebreak"></div>')
            elif key in hooks:
                out.append(hooks[key]())
            i += 1
            continue
        m = re.match(r"(#{1,4})\s+(.*)", s)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            i += 1
            continue
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)$", s)
        if m:
            out.append(f'<figure role="img" aria-label="{html.escape(m.group(1))}">{svg_inline(md_path, m.group(2))}</figure>')
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(t + "</tbody></table>")
            continue
        if s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f'<div class="card"><p>{inline(" ".join(buf))}</p></div>')
            continue
        if re.match(r"(- |\d+\. )", s):
            ordered = bool(re.match(r"\d+\. ", s))
            items = []
            while i < len(lines) and re.match(r"(- |\d+\. )", lines[i].strip()):
                item = re.sub(r"^(- |\d+\. )", "", lines[i].strip())
                i += 1
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    item += " " + lines[i].strip()
                    i += 1
                if item.startswith("[ ] "):
                    items.append(f'<li class="check">{inline(item[4:])}</li>')
                else:
                    items.append(f"<li>{inline(item)}</li>")
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#|>|\||- |\d+\. |!\[|<!--)", lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        para = " ".join(buf)
        cls = ' class="caption"' if re.fullmatch(r"\*[^*].*[^*]\*", para) else ""
        out.append(f"<p{cls}>{inline(para)}</p>")
    return "\n".join(out)


# ---------------------------------------------------------------- document
def build_html(lang):
    cfg = LANGS[lang]
    article_path = ROOT / cfg["article"]
    text = article_path.read_text(encoding="utf-8")
    title_m = re.match(r"#\s+(.+)\n", text)
    if not title_m:
        sys.exit(f"{cfg['article']}: first line must be the H1 title")
    title = title_m.group(1).strip()
    body_md = text[title_m.end():]

    prompt_files = sorted((ROOT / "prompts" / lang).glob("0*.md"))
    if len(prompt_files) != len(cfg["prompts"]):
        sys.exit(f"expected {len(cfg['prompts'])} prompts in prompts/{lang}, found {len(prompt_files)}")

    def prompts_html():
        parts = []
        for n, (pf, (who, output)) in enumerate(zip(prompt_files, cfg["prompts"]), 1):
            src = pf.read_text(encoding="utf-8")
            h1 = re.match(r"#\s+(.+)\n", src)
            if not h1:
                sys.exit(f"{pf}: missing H1")
            if output not in src:
                sys.exit(f"{pf}: expected output file {output} is not named in the prompt")
            rel = pf.relative_to(ROOT)
            parts.append(
                f'<section class="prompt"><div class="label">{cfg["prompt_label"]} {n:02d}</div>'
                f"<h2>{inline(h1.group(1))}</h2>"
                f'<p class="meta">{cfg["who"]} {html.escape(who)} · {cfg["output"]}: <code>{output}</code></p>'
                f'<div class="promptbox">{md_to_html(src[h1.end():], pf)}</div>'
                f'<p class="source">{cfg["source"]}: <code>{rel}</code></p></section>')
        return "\n".join(parts)

    def checklist_html():
        p = ROOT / "templates" / lang / "RELEASE_CHECKLIST.md"
        return f'<section class="checklist">{md_to_html(p.read_text(encoding="utf-8"), p)}</section>'

    body = md_to_html(body_md, article_path, {"insert:prompts": prompts_html, "insert:checklist": checklist_html})
    for marker in ("insert:prompts", "insert:checklist"):
        if f"<!-- {marker} -->" not in body_md:
            sys.exit(f"{cfg['article']}: marker <!-- {marker} --> is missing")

    stages = "".join(f'<div class="chip"><span>{n:02d}</span>{s}</div>' for n, s in enumerate(cfg["stages"], 1))
    slogan = "<br>".join(html.escape(s) for s in cfg["slogan"])
    colophon = "".join(f"<p>{p}</p>" for p in cfg["colophon"])
    colophon += f'<p class="digest">{cfg["digest"]}: <code>{digest(sources_for(lang))[:16]}</code></p>'
    fonts = (TOOLS / "pdf" / "fonts").as_uri()
    css = (TOOLS / "pdf" / "style.css").read_text(encoding="utf-8").replace("{{FONTS}}", fonts)
    css = css.replace("{{HEADER_RIGHT}}", cfg["header_right"]).replace("{{FOOTER_LEFT}}", cfg["footer_left"])

    return f"""<!doctype html>
<html lang="{cfg['html_lang']}"><head><meta charset="utf-8">
<title>{html.escape(title)} | Independent AI Review Loop</title>
<style>{css}</style></head><body>
<section class="cover">
  <div class="brand">IRL / INDEPENDENT AI REVIEW LOOP</div>
  <div class="kicker">{cfg['cover_kicker']}</div>
  <h1>{html.escape(title)}</h1>
  <p class="subtitle">{html.escape(cfg['cover_subtitle'])}</p>
  <div class="chips">{stages}</div>
  <p class="slogan">{slogan}</p>
  <div class="coverfoot"><strong>{cfg['cover_label']}</strong><br>{cfg['cover_date']}</div>
</section>
<main>{body}
<section class="colophon"><h3>{cfg['colophon_title']}</h3>{colophon}</section>
</main></body></html>"""


def find_chrome():
    cands = [os.environ.get("CHROME"),
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Chromium.app/Contents/MacOS/Chromium",
             shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")]
    for c in cands:
        if c and Path(c).exists():
            return c
    sys.exit("Chrome/Chromium not found; set CHROME=/path/to/chrome")


def print_pdf(chrome, html_text, out_pdf):
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "doc.html"
        src.write_text(html_text, encoding="utf-8")
        profile = Path(tmp) / "profile"
        cmd = [chrome, "--headless", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
               f"--user-data-dir={profile}", "--allow-file-access-from-files",
               "--no-pdf-header-footer", "--generate-pdf-document-outline",
               f"--print-to-pdf={out_pdf}", src.as_uri()]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)


def write_manifest():
    lines = []
    for lang in LANGS:
        for p in sources_for(lang):
            lines.append(f"{sha256(p)}  {p}")
        lines.append(f"{sha256(LANGS[lang]['pdf'])}  {LANGS[lang]['pdf']}")
    seen, uniq = set(), []
    for l in lines:
        if l not in seen:
            seen.add(l)
            uniq.append(l)
    MANIFEST.write_text("\n".join(uniq) + "\n", encoding="utf-8")


def check():
    if not MANIFEST.exists():
        print("FAIL: manifest missing; run tools/build_pdfs.py")
        return 1
    bad = 0
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        h, p = line.split("  ", 1)
        if not (ROOT / p).exists() or sha256(p) != h:
            print(f"STALE: {p}")
            bad += 1
    expected = {p for lang in LANGS for p in sources_for(lang) + [LANGS[lang]["pdf"]]}
    listed = {l.split("  ", 1)[1] for l in MANIFEST.read_text(encoding="utf-8").splitlines()}
    for p in sorted(expected - listed):
        print(f"NOT IN MANIFEST: {p}")
        bad += 1
    print("OK: PDFs match the current sources" if not bad else f"FAIL: {bad} mismatch(es); rebuild the PDFs")
    return 1 if bad else 0


def main():
    if "--check" in sys.argv[1:]:
        sys.exit(check())
    chrome = find_chrome()
    for lang, cfg in LANGS.items():
        out = ROOT / cfg["pdf"]
        print_pdf(chrome, build_html(lang), out)
        print(f"built {cfg['pdf']}")
    write_manifest()
    print(f"wrote {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
