#!/usr/bin/env python3
"""render.py — generate themed standalone SVG cards for the profile README.

Data source:
  • GITHUB_TOKEN set  → GitHub GraphQL (EXACT per-day contribution counts).
    GitHub Actions injects this automatically, so the live profile is always exact.
  • otherwise         → bundled st.json (scraped public levels, approximate).

Fonts are base64-embedded (@font-face, data: URIs) so the SVGs render with
Bricolage Grotesque / Fragment Mono inside GitHub's <img> (external fonts don't
load there). Each card is written twice: cards/<name>.dark.svg + .light.svg.
"""
import os, sys, json, base64, importlib, urllib.request, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine
from engine import BASE_CSS, REDUCED

OUT = os.path.join(HERE, "cards")
os.makedirs(OUT, exist_ok=True)
CARDS = ["header", "about", "stack", "stats", "streak", "contrib", "activity", "coding", "repos", "connect"]  # render order
USER = engine.USER

FONT_FAM = {"b5": ("Bricolage Grotesque", 500), "b7": ("Bricolage Grotesque", 700),
            "b8": ("Bricolage Grotesque", 800), "mo": ("Fragment Mono", 400)}
_ffcss = None


def font_css():
    global _ffcss
    if _ffcss is not None:
        return _ffcss
    css = ""
    for key, fn in engine.FONT_FILES.items():
        p = os.path.join(HERE, "fonts", fn)
        if not os.path.exists(p):
            continue
        b = base64.b64encode(open(p, "rb").read()).decode()
        fam, wt = FONT_FAM[key]
        css += (f"@font-face{{font-family:'{fam}';font-weight:{wt};font-style:normal;"
                f"src:url(data:font/woff;base64,{b}) format('woff');}}")
    _ffcss = css
    return css


def _bucket_levels(days):
    """Derive GitHub-style 0-4 intensity levels from exact counts (quartiles)."""
    nz = sorted(c for _, c in days if c > 0)
    if not nz:
        return [[d, 0] for d, _ in days]
    def q(p):
        return nz[min(len(nz) - 1, int(len(nz) * p))]
    th = [q(.25), q(.5), q(.75), q(.93)]
    return [[d, (0 if c == 0 else 1 + sum(c > t for t in th))] for d, c in days]


GQL = """query($u: String!) {
  user(login: $u) {
    createdAt
    followers { totalCount }
    repositoriesContributedTo(contributionTypes: [COMMIT, PULL_REQUEST, ISSUE]) { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    repositories(ownerAffiliations: OWNER, first: 100, isFork: false, privacy: PUBLIC, orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        description
        url
        stargazerCount
        primaryLanguage { name color }
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}"""


def gql_load(token):
    # Fetch via `gh api graphql` (Go HTTP client, fresh data) instead of urllib:
    # during year-end recalculation GitHub's edge serves STALE contribution data
    # to Python HTTP clients but fresh data to gh. gh is preinstalled on runners.
    import subprocess
    env = dict(os.environ, GH_TOKEN=token)
    proc = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={GQL}", "-f", f"u={USER}"],
        capture_output=True, text=True, env=env, timeout=60)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr[:200])
    out = json.loads(proc.stdout)
    if "errors" in out:
        raise RuntimeError(str(out["errors"])[:200])
    u = out["data"]["user"]; cc = u["contributionsCollection"]; cal = cc["contributionCalendar"]
    days = [[d["date"], d["contributionCount"]] for w in cal["weeks"] for d in w["contributionDays"]]
    days = [x for x in days if x[0] <= dt.date.today().isoformat()]   # calendar carries future zero-days
    levels = _bucket_levels(days)
    langs = {}
    for n in u["repositories"]["nodes"]:
        for e in n["languages"]["edges"]:
            k = e["node"]["name"]
            langs.setdefault(k, [0, e["node"]["color"] or "#888888"])
            langs[k][0] += e["size"]
    base = json.load(open(os.path.join(HERE, "st.json"), encoding="utf-8"))  # featured/cp/links
    # streaks must be recomputed from the LIVE calendar, not inherited from the snapshot
    cur, cs, ce, longest, ls, le = engine.streaks(days)
    if longest < base["longest_streak"]:        # calendar window is ~1yr; keep the all-time record
        longest, ls, le = base["longest_streak"], base["long_start"], base["long_end"]
    # featured repos: live stars / language / description (curated copy in st.json is kept when set)
    by_name = {n["name"].lower(): n for n in u["repositories"]["nodes"]}
    featured = []
    for f in base["featured"]:
        n = by_name.get(f["name"].lower())
        if n:
            pl = n["primaryLanguage"] or {}
            f = dict(f, stars=n["stargazerCount"],
                     desc=f["desc"] or (n["description"] or ""),
                     lang=pl.get("name") or f["lang"],
                     color=pl.get("color") or f["color"])
        featured.append(f)
    langs_l = sorted(([k, v[0], v[1]] for k, v in langs.items()), key=lambda x: -x[1])
    return dict(base,
                days=days, levels=levels, total=cal["totalContributions"],
                current_streak=cur, cur_start=cs, cur_end=ce,
                longest_streak=longest, long_start=ls, long_end=le,
                langs=langs_l, featured=featured,
                active_days=sum(1 for _, c in days if c),
                commits=cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
                prs=u["pullRequests"]["totalCount"], issues=u["issues"]["totalCount"],
                repos=u["repositories"]["totalCount"],
                stars=sum(n["stargazerCount"] for n in u["repositories"]["nodes"]),
                followers=u["followers"]["totalCount"],
                contributed=u["repositoriesContributedTo"]["totalCount"],
                years=max(1, (dt.date.today() - dt.date.fromisoformat(u["createdAt"][:10])).days // 365),
                approx=False)


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    st = None
    if token:
        try:
            st = gql_load(token); print("data: live GraphQL (exact counts)")
        except Exception as e:
            print("GraphQL failed -> st.json fallback:", repr(e)[:160])
    if st is None:
        st = json.load(open(os.path.join(HERE, "st.json"), encoding="utf-8"))
        print("data: bundled st.json (approximate levels)")
    engine.ST = st
    ff = font_css()
    for theme in ("dark", "light"):
        engine.apply_theme(theme)
        for m in [k for k in list(sys.modules) if k.startswith("card_")]:
            del sys.modules[m]
        for name in CARDS:
            mod = importlib.import_module(f"card_{name}")
            r = mod.build(st)
            w, h, body, css = int(r["w"]), int(r["h"]), r["body"], r.get("css", "")
            doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">'
                   f'<style>{ff}{BASE_CSS}{css}{REDUCED}</style>{body}</svg>')
            open(os.path.join(OUT, f"{name}.{theme}.svg"), "w", encoding="utf-8").write(doc)
        print(f"  {theme}: {len(CARDS)} cards -> profile/cards/*.{theme}.svg")
    print("done")


if __name__ == "__main__":
    main()
