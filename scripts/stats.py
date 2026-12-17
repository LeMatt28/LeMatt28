#!/usr/bin/env python3
"""Génère assets/stats.svg à partir de tous les dépôts accessibles (privés et équipe compris).

À lancer depuis sa machine (gh connecté + SSH). Seuls des totaux sont écrits : aucun nom de dépôt.
"""
import json
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

# Toutes les adresses utilisées dans Git, y compris celles mal saisies.
EMAILS = {
    "matteo.castronovo@epitech.eu",
    "matteo.castronvo@epitech.eu",
    "matteo.castronovo@epitech",
    "235053221+lematt28@users.noreply.github.com",
}
IGNORES = {"Jupyter Notebook", "HTML"}


def run(*cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, errors="replace").stdout


def api(path):
    lines = run("gh", "api", "--paginate", path, "--jq", ".[]").splitlines()
    return [json.loads(line) for line in lines if line]


def main():
    repos = api("user/repos?per_page=100&affiliation=owner,collaborator,organization_member")
    repos = [r for r in repos if not r["fork"] and r["name"] != r["owner"]["login"]]
    commits, travailles, langages, echecs = {}, 0, {}, 0

    with tempfile.TemporaryDirectory() as tmp:
        for i, repo in enumerate(repos):
            dest = f"{tmp}/{i}"
            try:
                run("git", "clone", "-q", "--bare", "--filter=blob:none", repo["ssh_url"], dest)
                log = run("git", "-C", dest, "log", "--all", "--format=%H %at %ae")
            except subprocess.CalledProcessError:
                echecs += 1
                continue
            miens = {}
            for line in log.splitlines():
                sha, date, email = (line.split(" ", 2) + [""])[:3]
                if email.lower() in EMAILS:
                    miens[sha] = int(date)
            if not miens:
                continue
            travailles += 1
            commits.update(miens)  # un même commit présent dans deux dépôts compte une fois
            for name, size in json.loads(run("gh", "api", f"repos/{repo['full_name']}/languages")).items():
                if name not in IGNORES:
                    langages[name] = langages.get(name, 0) + size

    depuis = (datetime.now(timezone.utc) - timedelta(days=365)).timestamp()
    cards = [
        (len(commits), "commits au total"),
        (sum(d >= depuis for d in commits.values()), "commits sur 1 an"),
        (travailles, "dépôts travaillés"),
        (len(langages), "langages pratiqués"),
    ]
    print(cards, f"| {len(repos)} dépôts lus, {echecs} inaccessibles")
    write_svg(cards, langages)


def write_svg(cards, sizes):
    # couleurs officielles de GitHub pour les langages les plus courants
    colors = {
        "Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "CSS": "#663399",
        "Shell": "#89e051", "PowerShell": "#012456", "PHP": "#4F5D95", "C": "#555555",
        "Dockerfile": "#384d54", "Makefile": "#427819",
    }
    top = sorted(sizes, key=sizes.get, reverse=True)[:6]
    total = sum(sizes[n] for n in top) or 1
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260">',
        "<style>text{font-family:'Segoe UI',Ubuntu,Helvetica,Arial,sans-serif}"
        ".f{animation:f .8s ease-out both}@keyframes f{from{opacity:0}to{opacity:1}}"
        ".b{transform-origin:40px 0;animation:g 1.4s ease-out both}@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
        "</style>",
        '<rect width="1200" height="260" rx="16" fill="#0b1220"/>',
    ]
    for i, (value, label) in enumerate(cards):
        x = 40 + i * 285
        svg.append(
            f'<g class="f" style="animation-delay:{i * .15}s">'
            f'<rect x="{x}" y="28" width="265" height="100" rx="12" fill="#132a46"/>'
            f'<text x="{x + 132}" y="80" text-anchor="middle" font-size="40" font-weight="700" fill="#38bdf8">{value}</text>'
            f'<text x="{x + 132}" y="108" text-anchor="middle" font-size="15" fill="#94a3b8">{label}</text></g>'
        )
    x = 40.0
    svg.append('<g class="b">')
    for name in top:
        width = 1120 * sizes[name] / total
        svg.append(f'<rect x="{x:.1f}" y="162" width="{width:.1f}" height="14" fill="{colors.get(name, "#94a3b8")}"/>')
        x += width
    svg.append("</g>")
    for i, name in enumerate(top):
        cx = 46 + (i % 3) * 380
        cy = 208 + (i // 3) * 28
        svg.append(
            f'<circle cx="{cx}" cy="{cy - 5}" r="6" fill="{colors.get(name, "#94a3b8")}"/>'
            f'<text x="{cx + 16}" y="{cy}" font-size="16" fill="#e2e8f0">{escape(name)} '
            f'<tspan fill="#94a3b8">{100 * sizes[name] / total:.1f} %</tspan></text>'
        )
    svg.append("</svg>")
    target = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"
    target.write_text("\n".join(svg), encoding="utf-8")


if __name__ == "__main__":
    main()
