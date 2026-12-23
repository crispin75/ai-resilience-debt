"""Build the website from README.md and docs/. Usage: python website/build.py
Needs: pip install "mkdocs-material==9.8.3". Output: website/_site"""
import json, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = HERE / "_src"
REPO = "https://github.com/crispin75/ai-resilience-debt/blob/main/"


def web_name(path):  # docs/CASE_STUDIES.md -> case-studies.md
    return "index.md" if path == "README.md" else path.removeprefix("docs/").lower().replace("_", "-")


def convert(rel):
    text = (ROOT / rel).read_text(encoding="utf-8").replace("\r\n", "\n")
    if rel != "README.md":
        # The site has its own menu, page contents and previous/next links.
        text = re.sub(r"\A(?:>.*\n)+\n", "", text)
        text = re.sub(r"<details>\n<summary><b>On this page</b></summary>\n.*?</details>\n\n?", "", text, count=1, flags=re.S)
        text = re.sub(r"\n---\n\n[^\n]*Back to top.*\Z", "\n", text, flags=re.S)
    else:
        text = re.sub(r"\[!\[DOI\]\([^)]*\)\]\(([^)]*)\)", r"**DOI:** [10.5281/zenodo.25483352](\1)", text)
        text = text.replace("Every page has a menu at the top and links to the previous and next page at the bottom.\n", "")
    text = text.replace("<details>", '<details markdown="1">')
    text = re.sub(r"\$`([^`]+)`\$", r"\\(\1\\)", text)
    text = re.sub(r"```math\n(.*?)\n```", r"\\[\n\1\n\\]", text, flags=re.S)

    def link(m):
        url, sep, frag = m[1].partition("#")
        if not url or re.match(r"[a-z]+:", url):
            return m[0]
        target = (ROOT / rel).parent.joinpath(url).resolve().relative_to(ROOT).as_posix()
        if target == "README.md" or target.startswith("docs/"):
            up = "../" * web_name(rel).count("/")
            return "](" + up + web_name(target) + sep + frag + ")"
        return "](" + REPO + target + sep + frag + ")"

    text = re.sub(r"\]\(([^)\s]+)\)", link, text)
    if rel == "README.md":
        desc = ("AI Resilience Debt is the gap between what you need to stay in control of AI-supported "
                "work and what you really have. A manifesto and practical framework by Antonio García.")
    else:
        desc = re.search(r"\*\*In short:\*\*\s*(.+)", text)[1]
        desc = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", desc).replace("*", "").replace("\\(", "").replace("\\)", "")
        if len(desc) > 200:
            desc = desc[:200].rsplit(" ", 1)[0] + "…"
        desc = desc[0].upper() + desc[1:]
    out = SRC / web_name(rel)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"---\ndescription: {json.dumps(desc, ensure_ascii=False)}\n---\n\n{text}", encoding="utf-8", newline="\n")


shutil.rmtree(SRC, ignore_errors=True)
for f in [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md"))]:
    convert(f.relative_to(ROOT).as_posix())
shutil.copytree(HERE / "assets", SRC / "assets")
shutil.copytree(HERE / "root", SRC, dirs_exist_ok=True)  # e.g. Google verification file
sys.exit(subprocess.call([sys.executable, "-m", "mkdocs", "build", "--strict", "--clean", "-f", "mkdocs.yml"], cwd=HERE))
