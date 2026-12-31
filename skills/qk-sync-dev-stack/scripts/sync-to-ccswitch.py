#!/usr/bin/env python3
"""将 qk-dev-stack/skills/* 增量幂等同步到本机 CC Switch，并按数据库开关同步软链到各工具目录。"""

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

# CC Switch 数据库开关列与对应本机工具 skills 目录的映射
TOOL_TARGETS: list[tuple[str, pathlib.Path, bool]] = [
    # (db_column, target_dir, supports_disable_model_invocation)
    ("enabled_claude", pathlib.Path.home() / ".claude" / "skills", True),
    ("enabled_dsh", pathlib.Path.home() / ".dsh" / "skills", True),
    ("enabled_agy", pathlib.Path.home() / ".gemini" / "config" / "skills", False),
    ("enabled_codex", pathlib.Path.home() / ".codex" / "skills", False),
    ("enabled_gemini", pathlib.Path.home() / ".gemini" / "skills", False),
]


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


def default_enables(directory: str) -> dict[str, int]:
    """默认启用策略：支持 disable-model-invocation 的工具全开；其他工具仅开非 principle skill。"""
    is_principle = directory.startswith("qk-principle-")
    result: dict[str, int] = {}
    for col, target_dir, supports_dmi in TOOL_TARGETS:
        if not target_dir.is_dir():
            result[col] = 0
        elif supports_dmi:
            result[col] = 1
        else:
            result[col] = 0 if is_principle else 1
    return result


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


def sync_symlink(src: pathlib.Path, dst: pathlib.Path, should_exist: bool, dry_run: bool) -> str:
    if should_exist:
        if dst.is_symlink():
            if dst.resolve() == src.resolve():
                return "ok"
            # 指向别处，跳过不覆盖
            return "conflict"
        if dst.exists():
            return "conflict"
        if not dry_run:
            dst.symlink_to(src)
        return "linked"
    else:
        if dst.is_symlink():
            try:
                target = pathlib.Path(os.readlink(dst))
                if target == src or target.resolve() == src.resolve():
                    if not dry_run:
                        dst.unlink()
                    return "unlinked"
            except OSError:
                pass
        return "ok"


def main() -> None:
    parser = argparse.ArgumentParser(description="同步 qk-dev-stack skills 到本机 CC Switch 并同步工具软链")
    parser.add_argument("--repo", type=pathlib.Path, default=DEFAULT_REPO, help="qk-dev-stack 本地仓库路径")
    parser.add_argument("--no-pull", action="store_true", help="跳过 git pull，直接同步本地工作区")
    parser.add_argument("--no-links", action="store_true", help="只同步到 ~/.cc-switch/skills 与 DB，不更新工具目录软链")
    parser.add_argument(
        "--apply-default-enables",
        action="store_true",
        help="将本仓库所有 skill 的工具开关重置为默认策略（Claude/dsh 全开，agy/codex/gemini 仅开非 principle）",
    )
    parser.add_argument("--prune", action="store_true", help="清理上次由本仓库同步、现已从仓库删除的旧 skill 及软链")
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
    enables_map: dict[str, dict[str, int]] = {}

    tool_cols = [col for col, _, _ in TOOL_TARGETS]
    select_cols = ", ".join(["content_hash", "name", "description"] + tool_cols)

    for src in skill_dirs:
        directory = src.name
        skill_id = f"local:{directory}"
        dst = DST_ROOT / directory
        src_hash = dir_hash(src)
        name, desc = parse_frontmatter(src / "SKILL.md")

        row = cur.execute(
            f"SELECT {select_cols} FROM skills WHERE id = ?",
            (skill_id,),
        ).fetchone()
        dst_matches = dst.is_dir() and not dst.is_symlink() and dir_hash(dst) == src_hash

        defaults = default_enables(directory)
        if row:
            existing_enables = {col: int(row[3 + i]) for i, col in enumerate(tool_cols)}
            target_enables = defaults if args.apply_default_enables else existing_enables
        else:
            target_enables = defaults
        enables_map[directory] = target_enables

        needs_content_sync = not (
            row and row[0] == src_hash and row[1] == name and row[2] == desc and dst_matches
        )
        needs_enable_update = bool(
            row and args.apply_default_enables and target_enables != {
                col: int(row[3 + i]) for i, col in enumerate(tool_cols)
            }
        )

        if not needs_content_sync and not needs_enable_update:
            unchanged.append(directory)
            continue

        if row:
            updated.append(directory)
        else:
            added.append(directory)

        if args.dry_run:
            continue

        if needs_content_sync:
            DST_ROOT.mkdir(parents=True, exist_ok=True)
            if dst.is_symlink():
                dst.unlink()
            elif dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)

        if row:
            set_clauses = ["name = ?", "description = ?", "directory = ?", "content_hash = ?", "updated_at = ?"]
            params: list[object] = [name, desc, directory, src_hash, now]
            if args.apply_default_enables:
                for col in tool_cols:
                    set_clauses.append(f"{col} = ?")
                    params.append(target_enables[col])
            params.append(skill_id)
            cur.execute(f"UPDATE skills SET {', '.join(set_clauses)} WHERE id = ?", params)
        else:
            cur.execute(
                """INSERT INTO skills
                   (id, name, description, directory, repo_owner, repo_name, repo_branch, readme_url,
                    enabled_claude, enabled_codex, enabled_gemini, enabled_opencode,
                    installed_at, content_hash, updated_at,
                    enabled_hermes, enabled_grokbuild, enabled_mcode, enabled_agy, enabled_kimi, enabled_dsh)
                   VALUES (?, ?, ?, ?, NULL, NULL, 'main', NULL,
                           ?, ?, ?, 0,
                           ?, ?, ?,
                           0, 0, 0, ?, 0, ?)""",
                (
                    skill_id,
                    name,
                    desc,
                    directory,
                    target_enables["enabled_claude"],
                    target_enables["enabled_codex"],
                    target_enables["enabled_gemini"],
                    now,
                    src_hash,
                    now,
                    target_enables["enabled_agy"],
                    target_enables["enabled_dsh"],
                ),
            )

    # 同步各工具目录软链
    link_stats: dict[str, dict[str, int]] = {}
    if not args.no_links:
        for col, target_dir, _ in TOOL_TARGETS:
            if not target_dir.is_dir():
                continue
            stats = {"linked": 0, "unlinked": 0, "conflict": 0}
            for directory, emap in enables_map.items():
                src = DST_ROOT / directory
                dst = target_dir / directory
                res = sync_symlink(src, dst, bool(emap[col]), args.dry_run)
                if res in stats:
                    stats[res] += 1
            link_stats[str(target_dir)] = stats

    pruned: list[str] = []
    if args.prune and stale:
        for directory in stale:
            skill_id = f"local:{directory}"
            dst = DST_ROOT / directory
            pruned.append(directory)
            if args.dry_run:
                continue
            for _, target_dir, _ in TOOL_TARGETS:
                if target_dir.is_dir():
                    sync_symlink(dst, target_dir / directory, False, dry_run=False)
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
    for tdir, st in link_stats.items():
        print(f"{prefix}links {tdir}: linked={st['linked']} unlinked={st['unlinked']} conflict={st['conflict']}")


if __name__ == "__main__":
    main()
