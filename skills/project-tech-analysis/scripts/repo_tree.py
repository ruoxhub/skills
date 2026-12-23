#!/usr/bin/env python3
"""Print a depth-limited directory tree of a repository for technical documentation.

Uses `git ls-files` when the root is inside a git work tree, so ignored build
output never appears; otherwise walks the file system and skips common build
and dependency directories. Directories with more entries than --max-entries
are collapsed into a summary line, and every directory shows its file count.

Usage: python repo_tree.py <root> [--depth 3] [--max-entries 25] [--untracked]
"""

import argparse
import os
import subprocess
import sys

SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", "out", "target", ".next", ".nuxt",
    "__pycache__", ".venv", "venv", ".tox", ".mypy_cache", ".pytest_cache",
    "coverage", ".turbo", ".cache", ".idea", ".vscode", "vendor",
}


def list_files(root, include_untracked):
    command = ["git", "-C", root, "ls-files", "--cached"]
    if include_untracked:
        command += ["--others", "--exclude-standard"]
    try:
        result = subprocess.run(
            command,
            capture_output=True, text=True, encoding="utf-8", check=True,
        )
        files = [line for line in result.stdout.splitlines() if line]
        if files:
            return files
    except (OSError, subprocess.CalledProcessError):
        pass
    files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        rel = os.path.relpath(dirpath, root)
        for name in filenames:
            files.append(name if rel == "." else os.path.join(rel, name).replace(os.sep, "/"))
    return files


def build_tree(files):
    tree = {}
    for path in files:
        node = tree
        parts = path.split("/")
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        node.setdefault(parts[-1], None)
    return tree


def count_files(node):
    if node is None:
        return 1
    return sum(count_files(child) for child in node.values())


def render(node, prefix, depth, max_depth, max_entries, out):
    entries = sorted(node.items(), key=lambda kv: (kv[1] is None, kv[0].lower()))
    shown = entries[:max_entries]
    hidden = entries[max_entries:]
    for index, (name, child) in enumerate(shown):
        last = index == len(shown) - 1 and not hidden
        branch = "`-- " if last else "|-- "
        if child is None:
            out.append(f"{prefix}{branch}{name}")
            continue
        out.append(f"{prefix}{branch}{name}/  ({count_files(child)} files)")
        if depth < max_depth:
            render(child, prefix + ("    " if last else "|   "), depth + 1, max_depth, max_entries, out)
    if hidden:
        hidden_files = sum(count_files(child) for _, child in hidden)
        out.append(f"{prefix}`-- ... {len(hidden)} more entries ({hidden_files} files)")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--depth", type=int, default=3)
    parser.add_argument("--max-entries", type=int, default=25)
    parser.add_argument("--untracked", action="store_true",
                        help="also list untracked files that are not git-ignored")
    args = parser.parse_args()

    root = os.path.abspath(args.root)
    files = list_files(root, args.untracked)
    if not files:
        print(f"no files found under {root}", file=sys.stderr)
        return 1
    out = [f"{os.path.basename(root)}/  ({len(files)} files)"]
    render(build_tree(files), "", 1, args.depth, args.max_entries, out)
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
