#!/usr/bin/env python3
"""Génère assets/stats.svg à partir de l'API GraphQL de GitHub (gh CLI)."""
import json
import os
import subprocess
from html import escape
from pathlib import Path

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 10) { edges { size node { name color } } }
      }
    }
  }
}
"""
# Les notebooks et le HTML généré écraseraient les vrais langages.
IGNORES = {"Jupyter Notebook", "HTML"}


def main():
    login = os.environ.get("GITHUB_REPOSITORY_OWNER", "LeMatt28")
    out = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={QUERY}", "-F", f"login={login}"],
        check=True, capture_output=True, text=True, encoding="utf-8",
    ).stdout
    user = json.loads(out)["data"]["user"]

    sizes, colors = {}, {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in IGNORES:
                continue
            sizes[name] = sizes.get(name, 0) + edge["size"]
            colors[name] = edge["node"]["color"] or "#94a3b8"
    top = sorted(sizes, key=sizes.get, reverse=True)[:6]
    total = sum(sizes[n] for n in top) or 1

    cards = [
        (user["repositories"]["totalCount"], "dépôts publics"),
        (len(sizes), "langages pratiqués"),
        (sum(r["stargazerCount"] for r in user["repositories"]["nodes"]), "étoiles reçues"),
    ]

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260">',
        "<style>text{font-family:'Segoe UI',Ubuntu,Helvetica,Arial,sans-serif}"
        ".f{animation:f .8s ease-out both}@keyframes f{from{opacity:0}to{opacity:1}}"
        ".b{transform-origin:40px 0;animation:g 1.4s ease-out both}@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
        "</style>",
        '<rect width="1200" height="260" rx="16" fill="#0b1220"/>',
    ]
    for i, (value, label) in enumerate(cards):
        x = 40 + i * 380
        svg.append(
            f'<g class="f" style="animation-delay:{i * .15}s">'
            f'<rect x="{x}" y="28" width="360" height="100" rx="12" fill="#132a46"/>'
            f'<text x="{x + 180}" y="80" text-anchor="middle" font-size="40" font-weight="700" fill="#38bdf8">{value}</text>'
            f'<text x="{x + 180}" y="108" text-anchor="middle" font-size="15" fill="#94a3b8">{label}</text></g>'
        )

    x = 40.0
    svg.append('<g class="b">')
    for name in top:
        width = 1120 * sizes[name] / total
        svg.append(f'<rect x="{x:.1f}" y="162" width="{width:.1f}" height="14" fill="{colors[name]}"/>')
        x += width
    svg.append("</g>")
    for i, name in enumerate(top):
        cx = 46 + (i % 3) * 380
        cy = 208 + (i // 3) * 28
        svg.append(
            f'<circle cx="{cx}" cy="{cy - 5}" r="6" fill="{colors[name]}"/>'
            f'<text x="{cx + 16}" y="{cy}" font-size="16" fill="#e2e8f0">{escape(name)} '
            f'<tspan fill="#94a3b8">{100 * sizes[name] / total:.1f} %</tspan></text>'
        )
    svg.append("</svg>")

    target = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"
    target.write_text("\n".join(svg), encoding="utf-8")


if __name__ == "__main__":
    main()
