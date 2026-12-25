#!/usr/bin/env python3
"""扫描 GitHub 上的视频制作 Skill。只依赖标准库和已登录的 gh CLI。

  python3 scripts/scan.py            扫描：刷新 star、记录历史、写出 data/candidates.json
  python3 scripts/scan.py --render   只根据 data/skills.json 重新生成 README.md 和 README.en.md

新候选不会自动收录：读过内容、写好研究报告后，再写入 skills.json 或 ignored.json。
"""
import concurrent.futures as cf
import csv
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TODAY = dt.datetime.now(dt.timezone.utc).date()


def load(path, default):
    return json.loads(path.read_text("utf-8")) if path.exists() else default


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", "utf-8")


def gh(endpoint, **params):
    """返回 JSON；仓库不存在时返回 None；其他错误重试后抛出。"""
    cmd = ["gh", "api", "-X", "GET", endpoint]
    for k, v in params.items():
        cmd += ["-f", f"{k}={v}"]
    for attempt in range(4):
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0:
            return json.loads(p.stdout)
        if re.search(r"HTTP (404|451)", p.stderr):
            return None
        time.sleep(20 if "rate limit" in p.stderr.lower() else 2 ** attempt)
    raise RuntimeError(f"gh api {endpoint} 失败: {p.stderr.strip()[:300]}")


def facts(r):
    return {
        "stars": r["stargazers_count"],
        "forks": r["forks_count"],
        "open_issues": r["open_issues_count"],
        "created": r["created_at"][:10],
        "pushed": r["pushed_at"][:10],
        "license": (r.get("license") or {}).get("spdx_id") or "无",
        "archived": r["archived"],
        "description": r["description"] or "",
    }


def skill_paths(repo):
    """用无 blob 浅克隆列出仓库里的 SKILL.md；克隆失败返回 None。"""
    with tempfile.TemporaryDirectory() as tmp:
        url = f"https://github.com/{repo}.git"
        env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
        try:
            subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", url, tmp],
                           check=True, capture_output=True, timeout=60, env=env)
            out = subprocess.run(["git", "-C", tmp, "-c", "core.quotePath=false", "ls-tree", "-r", "--name-only", "HEAD"],
                                 check=True, capture_output=True, text=True).stdout
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            return None
    return [x for x in out.splitlines() if x.rsplit("/", 1)[-1].lower() == "skill.md"]


def lookup(names):
    """用 repo: 限定词批量查仓库（查询串上限 256 字符）。查不到的不会出现在结果里。"""
    batches, cur = [], ""
    for n in names:
        term = f"repo:{n}"
        if cur and len(cur) + len(term) + 1 > 250:
            batches.append(cur)
            cur = ""
        cur = f"{cur} {term}".strip()
    if cur:
        batches.append(cur)
    out = {}
    with cf.ThreadPoolExecutor(3) as ex:
        for res in ex.map(lambda q: gh("search/repositories", q=q, per_page=100), batches):
            for r in (res or {}).get("items", []):
                out[r["full_name"]] = r
    return out


def search(cfg):
    since = TODAY - dt.timedelta(days=cfg["rising_days"])
    jobs = [f"{q} stars:>={cfg['min_stars']}" for q in cfg["queries"]]
    # 新项目单独搜一遍，避免被老项目挤出前 100
    jobs += [f"{q} stars:>={cfg['rising_min_stars']} created:>={since}" for q in cfg["queries"][:6]]
    jobs += [f"{q} stars:>={cfg['style_min_stars']}" for q in cfg["style_queries"]]
    found = {}
    with cf.ThreadPoolExecutor(3) as ex:
        for res in ex.map(lambda q: gh("search/repositories", q=q, sort="stars", per_page=100), jobs):
            for r in (res or {}).get("items", []):
                found[r["full_name"]] = r
    return found


def scan():
    cfg = load(ROOT / "config.json", {})
    skills = load(DATA / "skills.json", {})
    ignored = load(DATA / "ignored.json", {})
    found = search(cfg)
    if not found:
        sys.exit("搜索没有返回任何结果，未改动数据")

    # 1. 刷新已收录项目；查不到的（删除、改名、转私有）保留旧数据并报告
    live = {**found, **lookup([n for n in skills if n not in found])}
    gone = [n for n in skills if n not in live]
    for n in skills:
        if n in live:
            skills[n].update(facts(live[n]))
    dump(DATA / "skills.json", skills)

    # 2. 当天 star 快照（同一天重跑会覆盖）
    hist = DATA / "stars.csv"
    rows = []
    if hist.exists():
        with hist.open(encoding="utf-8", newline="") as f:
            rows = [r for r in csv.reader(f) if r and r[0] not in ("date", str(TODAY))]
    rows += [[str(TODAY), n, s["stars"]] for n, s in skills.items() if n not in gone]
    with hist.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([["date", "repo", "stars"], *rows])

    # 3. 新候选：未处理过、与视频相关、确实含 SKILL.md
    # ignored 里的 recheck_at 表示 star 涨到该值时重新作为候选出现
    known = set(skills) | {n for n, v in ignored.items()
                           if not v.get("recheck_at") or n not in found
                           or found[n]["stargazers_count"] < v["recheck_at"]}
    rx = re.compile(cfg["relevance_regex"], re.I)
    todo = [r for n, r in found.items() if n not in known and not r["archived"]
            and rx.search(" ".join([n, r["description"] or "", *r.get("topics", [])]))]
    cands, failed = [], []
    with cf.ThreadPoolExecutor(8) as ex:
        for r, paths in zip(todo, ex.map(lambda r: skill_paths(r["full_name"]), todo)):
            if paths is None:
                failed.append(r["full_name"])
            elif paths:
                cands.append({"repo": r["full_name"], **facts(r), "skill_count": len(paths), "skill_paths": paths[:8]})
    cands.sort(key=lambda c: -c["stars"])
    dump(DATA / "candidates.json", {"date": str(TODAY), "gone": gone, "check_failed": failed, "candidates": cands})
    print(f"搜到 {len(found)} 个仓库，核查 {len(todo)} 个，新候选 {len(cands)} 个，查不到 {len(gone)} 个，核查失败 {len(failed)} 个")
    for c in cands:
        print(f"  {c['stars']:>7}  {c['repo']}  [{c['skill_count']} skill]  {c['description'][:90]}")


def report_path(repo, lang="zh"):
    return f"reports/{'en/' if lang == 'en' else ''}{repo.replace('/', '__')}.md"


TEXT = {
    "zh": {"out": "README.md", "tpl": "README.tpl.md", "summary": "summary", "view": "查看", "archived": "（已归档）",
           "head": "| 项目 | Star | 近 7 天 | 创建 | 许可证 | 一句话 | 报告 |", "sep": "：",
           "lic": {"NOASSERTION": "自定义"}},
    "en": {"out": "README.en.md", "tpl": "README.en.tpl.md", "summary": "summary_en", "view": "Read", "archived": " (archived)",
           "head": "| Project | Stars | Last 7 days | Created | License | Summary | Report |", "sep": ": ",
           "lic": {"NOASSERTION": "Custom", "无": "None"}},
}


def growth(days=7):
    """返回 {repo: 增量}，基准取 days 天前（含）之前最近的一次快照，没有则取最早一次。"""
    path = DATA / "stars.csv"
    if not path.exists():
        return {}
    series = {}
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            series.setdefault(r["repo"], []).append((r["date"], int(r["stars"])))
    cutoff = str(TODAY - dt.timedelta(days=days))
    out = {}
    for repo, pts in series.items():
        pts.sort()
        if len(pts) > 1:
            base = [p for p in pts if p[0] <= cutoff] or pts[:1]
            out[repo] = pts[-1][1] - base[-1][1]
    return out


def render():
    skills = load(DATA / "skills.json", {})
    cats = load(DATA / "categories.json", {})
    bad = [n for n, s in skills.items()
           if s.get("category") not in cats or not s.get("summary") or not s.get("summary_en")]
    if bad:
        sys.exit(f"缺少有效的 category、summary 或 summary_en: {bad}")
    delta = growth()
    items = sorted(skills.items(), key=lambda x: -x[1]["stars"])
    newest = sorted(items, key=lambda x: (x[1]["added"], x[1]["stars"]), reverse=True)[:10]

    for lang, t in TEXT.items():
        def row(n, s):
            d = f"{delta[n]:+,}" if n in delta else "–"
            rep = report_path(n, lang)
            link = f"[{t['view']}]({rep})" if (ROOT / rep).exists() else "–"
            text = s[t["summary"]].replace("|", "\\|").replace("\n", " ")
            return (f"| [{n}](https://github.com/{n}){t['archived'] if s.get('archived') else ''} | {s['stars']:,} | {d} "
                    f"| {s['created']} | {t['lic'].get(s['license'], s['license'])} | {text} | {link} |")

        lines = []
        for key, title in cats.items():
            sub = [row(n, s) for n, s in items if s["category"] == key]
            if sub:
                lines += [f"### {title[lang]}", "", t["head"], "|---|--:|--:|---|---|---|---|", *sub, ""]
        recent = [f"- {s['added']} [{n}](https://github.com/{n}){t['sep']}{s[t['summary']]}" for n, s in newest]
        out = (ROOT / "scripts" / t["tpl"]).read_text("utf-8")
        for k, v in {"count": str(len(skills)), "date": str(TODAY), "recent": "\n".join(recent),
                     "tables": "\n".join(lines).rstrip()}.items():
            out = out.replace("{{" + k + "}}", v)
        (ROOT / t["out"]).write_text(out, "utf-8")

    backlog = [n for n, _ in items if not all((ROOT / report_path(n, g)).exists() for g in TEXT)]
    print(f"README 中英文版已生成，共 {len(skills)} 个项目，{len(backlog)} 个待写报告（中英文都有才算完成）")
    print("待写报告（按 star 排序，前 10）:", ", ".join(backlog[:10]) or "无")


if __name__ == "__main__":
    if "--render" not in sys.argv:
        scan()
    render()
