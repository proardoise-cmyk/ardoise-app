"""Fabrique un document à partir d'un modèle HTML : un seul fichier HTML autonome, puis le PDF.

Usage : python assembler.py source.html [sortie.pdf]

Dans la source, {{ASSETS}} désigne le dossier assets du skill. Feuilles de style, polices et
KaTeX sont mis dans le HTML : il s'ouvre partout, sans Internet. Le PDF demande un navigateur
(Chrome, Chromium ou Edge). Sans navigateur, le HTML suffit : l'ouvrir, Ctrl+P, « Enregistrer
au format PDF », marges « Aucune », graphiques d'arrière-plan cochés.
"""
import base64
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
TYPES = {".woff2": "font/woff2", ".ttf": "font/ttf"}


def css(path):
    text = path.read_text(encoding="utf-8")
    # KaTeX propose chaque police en trois formats : le premier (woff2) suffit.
    text = re.sub(r',url\([^)]+\.(?:woff|ttf)\) format\("(?:woff|truetype)"\)', "", text)

    def inline(match):
        file = path.parent / match.group(1).strip("'\"")
        data = base64.b64encode(file.read_bytes()).decode()
        return f"url(data:{TYPES[file.suffix]};base64,{data})"

    return re.sub(r"url\(([^)]+)\)", inline, text)


def assemble(source):
    html = source.read_text(encoding="utf-8")
    html = re.sub(
        r'<link rel="stylesheet" href="\{\{ASSETS\}\}/([^"]+)">',
        lambda m: f"<style>{css(ASSETS / m.group(1))}</style>",
        html,
    )
    html = re.sub(
        r'<script src="\{\{ASSETS\}\}/([^"]+)"></script>',
        lambda m: "<script>"
        + (ASSETS / m.group(1)).read_text(encoding="utf-8").replace("</script", "<\\/script")
        + "</script>",
        html,
    )
    if "{{ASSETS}}" in html:
        sys.exit("Il reste {{ASSETS}} dans la source : reprendre les lignes <link> et <script> du modèle.")
    return html


def browser():
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        if shutil.which(name):
            return shutil.which(name)
    patterns = [
        os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        os.path.expanduser("~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome"),
        "/opt/pw-browsers/chromium-*/chrome-linux*/chrome",
    ]
    return next((hit for p in patterns for hit in glob.glob(p)), None)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    source = Path(sys.argv[1]).resolve()
    pdf = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else source.with_suffix(".pdf")
    page = pdf.with_suffix(".html")
    if page == source:
        page = pdf.with_name(pdf.stem + " (autonome).html")
    page.write_text(assemble(source), encoding="utf-8")
    print(f"HTML : {page}")

    exe = browser()
    if not exe:
        print("Pas de navigateur ici : donner le HTML à l'élève (Ctrl+P, Enregistrer au format PDF).")
        return
    pdf.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run(
            [exe, "--headless=new", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
             f"--user-data-dir={profile}", "--virtual-time-budget=15000",
             f"--print-to-pdf={pdf}", page.as_uri()],
            check=False, timeout=120, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    if not pdf.exists():
        sys.exit("Le PDF n'a pas pu être fabriqué : donner le HTML à l'élève.")
    print(f"PDF : {pdf}")


main()
