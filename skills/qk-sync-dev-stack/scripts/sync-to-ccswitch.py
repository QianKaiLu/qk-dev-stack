#!/usr/bin/env python3
"""将 qk-dev-stack/skills/* 增量幂等同步到本机 CC Switch（~/.cc-switch/skills 与 cc-switch.db）。"""

import argparse
import hashlib
import json
import os
import pathlib
import re
import shutil
import sqlite3
import subprocess
import sys
import time


DEFAULT_REPO = pathlib.Path(
    os.environ.get("QK_DEV_STACK_DIR", "/Users/qianqian/stock/qk-dev-stack")
)
CC_ROOT = pathlib.Path.home() / ".cc-switch"
DST_ROOT = CC_ROOT / "skills"
DB_PATH = CC_ROOT / "cc-switch.db"
MANIFEST_PATH = CC_ROOT / ".qk-dev-stack-managed.json"


def parse_frontmatter(md_path: pathlib.Path) -> tuple[str, str]:
    text = md_path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    name = md_path.parent.name
    desc = ""
    if m:
        block = m.group(1)
        nm = re.search(r"^name:\s*(.+)$", block, re.M)
        if nm:
            name = nm.group(1).strip().strip('"').strip("'")
        dm = re.search(r"^description:\s*(.+)$", block, re.M)
        if dm:
            desc = dm.group(1).strip().strip('"').strip("'")
    return name, desc


def dir_hash(d: pathlib.Path) -> str:
    h = hashlib.sha256()
    for p in sorted(d.rglob("*")):
        if p.is_file():
            rel = p.relative_to(d).as_posix()
            h.update(rel.encode("utf-8"))
            h.update(b"\0")
            h.update(p.read_bytes())
            h.update(b"\0")
    return h.hexdigest()


def git_pull_ff(repo: pathlib.Path, dry_run: bool) -> None:
    status = subprocess.run(
        ["git", "-C", str(repo), "status", "--porcelain"],
        capture_output=True,
        text=True,
        check=True,
    )
    if status.stdout.strip():
        print(
            f"[error] 仓库存在未提交改动，已中止 git pull；如要直接同步本地工作区请加 --no-pull:\n{status.stdout}",
            file=sys.stderr,
        )
        sys.exit(2)
    if dry_run:
        print(f"[dry-run] git -C {repo} pull --ff-only")
        return
    res = subprocess.run(
        ["git", "-C", str(repo), "pull", "--ff-only"],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print(f"[error] git pull --ff-only 失败:\n{res.stderr or res.stdout}", file=sys.stderr)
        sys.exit(res.returncode)
    out = (res.stdout or "").strip()
    if out:
        print(f"[git] {out}")


def main() -> None:
    parser = argparse.ArgumentParser(description="同步 qk-dev-stack skills 到本机 CC Switch")
    parser.add_argument("--repo", type=pathlib.Path, default=DEFAULT_REPO, help="qk-dev-stack 本地仓库路径")
    parser.add_argument("--no-pull", action="store_true", help="跳过 git pull，直接同步本地工作区")
    parser.add_argument("--prune", action="store_true", help="清理上次由本仓库同步、现已从仓库删除的旧 skill")
    parser.add_argument("--dry-run", action="store_true", help="仅预览变更，不写入磁盘或数据库")
    args = parser.parse_args()

    repo = args.repo.expanduser().resolve()
    src_root = repo / "skills"
    if not src_root.is_dir():
        print(f"[error] 未找到 skills 目录: {src_root}", file=sys.stderr)
        sys.exit(1)
    if not DB_PATH.is_file():
        print(f"[error] 未找到 CC Switch 数据库: {DB_PATH}", file=sys.stderr)
        sys.exit(1)

    if not args.no_pull:
        git_pull_ff(repo, args.dry_run)

    skill_dirs = sorted(
        d for d in src_root.iterdir() if d.is_dir() and (d / "SKILL.md").is_file()
    )
    current_names = {d.name for d in skill_dirs}

    prev_managed: set[str] = set()
    if MANIFEST_PATH.is_file():
        try:
            prev_managed = set(json.loads(MANIFEST_PATH.read_text(encoding="utf-8")).get("skills", []))
        except Exception:
            prev_managed = set()

    stale = sorted(prev_managed - current_names)

    conn = sqlite3.connect(str(DB_PATH))
    cur = conn.cursor()
    now = int(time.time())

    added: list[str] = []
    updated: list[str] = []
    unchanged: list[str] = []

    for src in skill_dirs:
        directory = src.name
        skill_id = f"local:{directory}"
        dst = DST_ROOT / directory
        src_hash = dir_hash(src)
        name, desc = parse_frontmatter(src / "SKILL.md")

        row = cur.execute(
            "SELECT content_hash, name, description FROM skills WHERE id = ?",
            (skill_id,),
        ).fetchone()
        dst_matches = dst.is_dir() and not dst.is_symlink() and dir_hash(dst) == src_hash

        if row and row[0] == src_hash and row[1] == name and row[2] == desc and dst_matches:
            unchanged.append(directory)
            continue

        if row:
            updated.append(directory)
        else:
            added.append(directory)

        if args.dry_run:
            continue

        DST_ROOT.mkdir(parents=True, exist_ok=True)
        if dst.is_symlink():
            dst.unlink()
        elif dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)

        if row:
            cur.execute(
                """UPDATE skills
                   SET name = ?, description = ?, directory = ?, content_hash = ?, updated_at = ?
                   WHERE id = ?""",
                (name, desc, directory, src_hash, now, skill_id),
            )
        else:
            cur.execute(
                """INSERT INTO skills
                   (id, name, description, directory, repo_owner, repo_name, repo_branch, readme_url,
                    enabled_claude, enabled_codex, enabled_gemini, enabled_opencode,
                    installed_at, content_hash, updated_at,
                    enabled_hermes, enabled_grokbuild, enabled_mcode, enabled_agy, enabled_kimi, enabled_dsh)
                   VALUES (?, ?, ?, ?, NULL, NULL, 'main', NULL,
                           0, 0, 0, 0,
                           ?, ?, ?,
                           0, 0, 0, 0, 0, 0)""",
                (skill_id, name, desc, directory, now, src_hash, now),
            )

    pruned: list[str] = []
    if args.prune and stale:
        for directory in stale:
            skill_id = f"local:{directory}"
            dst = DST_ROOT / directory
            pruned.append(directory)
            if args.dry_run:
                continue
            if dst.is_symlink():
                dst.unlink()
            elif dst.exists():
                shutil.rmtree(dst)
            cur.execute("DELETE FROM skills WHERE id = ?", (skill_id,))

    if not args.dry_run:
        conn.commit()
        MANIFEST_PATH.write_text(
            json.dumps(
                {"repo": str(repo), "updated_at": now, "skills": sorted(current_names)},
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
    conn.close()

    prefix = "[dry-run] " if args.dry_run else ""
    print(
        f"{prefix}total={len(skill_dirs)} added={len(added)} updated={len(updated)} "
        f"unchanged={len(unchanged)} stale={len(stale)} pruned={len(pruned)}"
    )
    if added:
        print(f"{prefix}added: {', '.join(added)}")
    if updated:
        print(f"{prefix}updated: {', '.join(updated)}")
    if stale and not args.prune:
        print(f"{prefix}stale (未删除，加 --prune 清理): {', '.join(stale)}")
    if pruned:
        print(f"{prefix}pruned: {', '.join(pruned)}")


if __name__ == "__main__":
    main()
