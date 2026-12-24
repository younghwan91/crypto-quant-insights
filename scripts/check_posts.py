"""Check that posts, READMEs and the audit page agree with each other (standard library only).

    python scripts/check_posts.py [repo root]

- every relative inline link and image in the Markdown files points at an existing file
- every post has .md, .txt, .py and .png, and its .md and both halves of its .txt open with
  the audit page's verdict
- both READMEs show that verdict in the lesson list and in the posts table
- chart scripts of retracted posts stamp the image, and no chart script plots random numbers
"""
from __future__ import annotations

import pathlib
import re
import sys

VERDICTS = {
    # audit page: (.md note, .txt note, README.md, README.ko.md and the Korean half of the .txt)
    "Retracted": ("> **Retracted", "[RETRACTED", "Retracted", "철회"),
    "Corrected": ("> **Correction", "[CORRECTION", "Corrected", "정정"),
}
LINK = re.compile(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)|(?:src|href|srcset)="([^"]+)"')

STAMP = re.compile(r"""^[^#\n]*['"]RETRACTED['"]""", re.M)
RANDOM = re.compile(r"^[^#\n]*(\brandom\.|\bimport random\b|\bfrom (numpy\.)?random\b|\bdefault_rng\b)", re.M)
NOT_A_CHART = "post_001_range_compression.py"  # needs quantbox and its price cache; no post uses its output


def check(root: pathlib.Path) -> list[str]:
    errors = []

    for md in [*root.glob("*.md"), *root.glob("docs/**/*.md"), *root.glob("insights/**/*.md")]:
        for match in LINK.finditer(md.read_text(encoding="utf-8")):
            target = (match[1] or match[2]).split("#")[0]
            if target and not re.match(r"[a-z]+:", target) and not (md.parent / target).exists():
                errors.append(f"{md.relative_to(root)}: broken link {target}")

    audit = (root / "docs/audit-2026-12.md").read_text(encoding="utf-8")
    verdicts = dict(re.findall(r"^\| (\d{3}) \| (\w+) \|", audit, re.M))
    posts = sorted(p.name[-3:] for p in root.glob("insights/post_*"))
    if posts != sorted(verdicts):
        errors.append(f"audit page lists {sorted(verdicts)}, insights/ has {posts}")

    readmes = {name: (root / name).read_text(encoding="utf-8").splitlines()
               for name in ("README.md", "README.ko.md")}
    for num in posts:
        if num not in verdicts:
            continue  # reported above
        if verdicts[num] not in VERDICTS:
            errors.append(f"audit page: post {num} has unknown verdict '{verdicts[num]}'")
            continue
        md_note, txt_note, en, ko = VERDICTS[verdicts[num]]
        folder = root / f"insights/post_{num}"
        for md in folder.glob("*.md"):
            files = {ext: md.with_suffix(ext) for ext in (".txt", ".py", ".png")}
            errors += [f"missing {f.relative_to(root)}" for f in files.values() if not f.exists()]
            if md_note not in md.read_text(encoding="utf-8")[:400]:
                errors.append(f"{md.relative_to(root)}: no '{md_note}' note at the top")
            if files[".txt"].exists():
                english, _, korean = files[".txt"].read_text(encoding="utf-8").partition("\n---\n")
                if not english.startswith(txt_note) or not korean.lstrip().startswith(f"[{ko}"):
                    errors.append(f"{files['.txt'].relative_to(root)}: English and Korean halves should "
                                  f"start with '{txt_note}' and '[{ko}'")
        if verdicts[num] == "Retracted":
            errors += [f"{py.relative_to(root)}: chart is not stamped RETRACTED"
                       for py in folder.glob("*.py") if py.name != NOT_A_CHART
                       and not STAMP.search(py.read_text(encoding="utf-8"))]
        if not list(folder.glob("*.md")):
            errors.append(f"missing write-up in {folder.relative_to(root)}")
        for (name, lines), word in zip(readmes.items(), (en, ko)):
            rows = [ln for ln in lines if f"insights/post_{num}/" in ln
                    and ln.startswith((f"- **{num[1:]}**", "| <a"))]
            if len(rows) != 2 or not all(f"*({word})*" in r or f"**{word}" in r for r in rows):
                errors.append(f"{name}: post {num} should be marked '{word}' in the list and the table")

    for py in root.glob("insights/**/*.py"):
        if RANDOM.search(py.read_text(encoding="utf-8")):
            errors.append(f"{py.relative_to(root)}: uses random numbers; plot sourced values")
    return errors


if __name__ == "__main__":
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
    problems = check(root)
    print("\n".join(problems) or "ok")
    sys.exit(bool(problems))
