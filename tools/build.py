#!/usr/bin/env python3
"""Refreshes the library: runs collectors, then the catalog, then the checks, and says what changed.

    python3 -I tools/build.py                     every collector
    python3 -I tools/build.py nix-dev nix-pills   only these sources
    python3 -I tools/build.py --no-collect        no collector: only the catalog and the checks

    -j N      collectors at the same time (default 2; some start worker processes or Nix builds of their own)
    --list    name every page that was added, removed or changed, not only how many

A collector fetches from upstream, so this needs the network, git, pandoc and, for the manuals and the options, Nix.
Downloads go to .work/ or to the folder in NIXLIB_WORK. NIXLIB_OUT=/some/folder writes everything there, for a trial.
The output of each collector is kept in logs/<source>.log in the work folder.
Exit code 1 when a collector failed or the checks found an error.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CATALOG, DOCS, WORK  # noqa: E402

TOOLS = Path(__file__).resolve().parent
SHOWN = 20


FIRST = ("nixos-options",)   # collected before every other source: see main()


def collectors() -> list[str]:
    return sorted(f.stem for f in (TOOLS / "collectors").glob("*.py") if not f.name.startswith("_"))


def state() -> dict[str, dict]:
    """Of every source in docs/: the revision in its catalog entry and a hash of each page."""
    out = {}
    for d in sorted(DOCS.iterdir()) if DOCS.exists() else []:
        if d.is_dir() and not d.name.endswith(".new"):
            entry = CATALOG / "sources" / f"{d.name}.json"
            source = json.loads(entry.read_text(encoding="utf-8")) if entry.exists() else {}
            out[d.name] = {
                "revision": f"{source.get('revision', '?')[:12]} of {source.get('date', '?')}",
                "pages": {f.relative_to(d).as_posix(): hashlib.sha256(f.read_bytes()).digest() for f in d.rglob("*.md")},
            }
    return out


def collect(name: str) -> tuple[str, bool, float, str]:
    start = time.monotonic()
    log = WORK / "logs" / f"{name}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "w", encoding="utf-8") as f:
        ok = subprocess.run([sys.executable, "-I", "-B", str(TOOLS / "collectors" / f"{name}.py")], cwd=TOOLS.parent, stdout=f, stderr=subprocess.STDOUT).returncode == 0
    lines = log.read_text(encoding="utf-8", errors="replace").strip().splitlines()
    return name, ok, time.monotonic() - start, "\n".join(lines[-1:] if ok else lines[-15:])


def tool(name: str, *args: str) -> int:
    print(f"\n== {name} {' '.join(args)}".rstrip(), flush=True)
    return subprocess.run([sys.executable, "-I", "-B", str(TOOLS / name), *args], cwd=TOOLS.parent).returncode


def report(before: dict[str, dict], after: dict[str, dict], everything: bool) -> None:
    print("\n== what changed in docs/")
    same = 0
    for name in sorted({*before, *after}):
        old, new = before.get(name, {"pages": {}}), after.get(name, {"pages": {}})
        a, b = old["pages"], new["pages"]
        added, removed = sorted(set(b) - set(a)), sorted(set(a) - set(b))
        changed = sorted(p for p in set(a) & set(b) if a[p] != b[p])
        if not (added or removed or changed) and old.get("revision") == new.get("revision"):
            same += 1
            continue
        if name not in after:
            print(f"{name}: gone ({len(a):,} pages)")
            continue
        was = f"{len(a):,} to " if name in before else "new, "
        rev = f"revision {new['revision']}" if old.get("revision") == new["revision"] else f"revision {old.get('revision', 'none')} to {new['revision']}"
        print(f"{name}: {was}{len(b):,} page{'s' if len(b) != 1 else ''}; {len(added):,} added, {len(removed):,} removed, {len(changed):,} changed; {rev}")
        for what, paths in (("added", added), ("removed", removed), ("changed", changed)):
            for p in paths if everything else paths[:0]:
                print(f"    {what}: docs/{name}/{p}")
    print(f"{same} source{'s' if same != 1 else ''} without a change")


def main() -> int:
    ap = argparse.ArgumentParser(description="Runs collectors, then the catalog, then the checks, and says what changed.")
    ap.add_argument("sources", nargs="*", help="the sources to collect again; none means all")
    ap.add_argument("--no-collect", action="store_true", help="run no collector: only the catalog and the checks")
    ap.add_argument("-j", "--jobs", type=int, default=2, help="collectors at the same time (default 2)")
    ap.add_argument("--list", action="store_true", help="name every page that was added, removed or changed")
    args = ap.parse_args()
    known = collectors()
    if unknown := [s for s in args.sources if s not in known]:
        ap.error(f"no collector for: {', '.join(unknown)}. There is: {', '.join(known)}")
    if args.no_collect and args.sources:
        ap.error("--no-collect runs no collector, so it takes no sources")
    names = [] if args.no_collect else args.sources or known
    before = state()
    failed = []
    if names:
        print(f"== {len(names)} collector{'s' if len(names) != 1 else ''}, {max(1, args.jobs)} at a time; logs in {WORK / 'logs'}", flush=True)
        # The manuals link to the options by the place each option has in docs/nixos-options, so that source goes first, alone.
        first = [n for n in names if n in FIRST]
        for group in (first, [n for n in names if n not in FIRST]):
            with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
                for name, ok, seconds, last in pool.map(collect, group):
                    print(f"{'ok    ' if ok else 'FAILED'} {name} ({seconds:.0f} s)" + ("\n" + last if not ok else f"  {last}"), flush=True)
                    if not ok:
                        failed.append(name)
    catalog = tool("catalog.py")
    check = tool("check.py") if catalog == 0 else 1
    report(before, state(), args.list)
    if failed:
        print(f"\nFAILED collectors: {', '.join(failed)}. What they had in docs/ before is still there.")
    if catalog:
        print("\nThe catalog could not be made, so the checks did not run.")
    return 1 if failed or catalog or check else 0


if __name__ == "__main__":
    sys.exit(main())
