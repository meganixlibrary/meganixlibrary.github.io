"""Nix builds and evaluations of upstream's expressions, in which nothing of the computer they run on goes in."""
from __future__ import annotations

import os
import subprocess
from pathlib import Path

from common import WORK, lock


def environment() -> dict[str, str]:
    """No channels, and no Nixpkgs configuration or overlays of the user."""
    home = WORK / "nix" / "home"
    home.mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k in ("PATH", "NIX_REMOTE", "NIX_SSL_CERT_FILE", "SSL_CERT_FILE")}
    env.update(HOME=str(home), NIX_PATH="", TZ="UTC", LC_ALL="C.UTF-8")
    return env


def nix_build(expression: Path, attribute: str, name: str, *args: str) -> Path:
    """The result of a Nix build of one attribute of an upstream file."""
    link = WORK / "nix" / name
    env = environment()
    with lock(f"nix-{name}"):
        r = subprocess.run(["nix-build", str(expression), "-A", attribute, *args, "--cores", "4", "--max-jobs", "2", "--out-link", str(link)],
                           env=env, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"nix-build -A {attribute}\n{r.stderr[-3000:]}")
    return link.resolve()


def nix_eval(expression: str) -> str:
    """The string that a Nix expression gives."""
    r = subprocess.run(["nix-instantiate", "--eval", "--raw", "--expr", expression], env=environment(), capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"nix-instantiate --eval\n{r.stderr[-3000:]}")
    return r.stdout
