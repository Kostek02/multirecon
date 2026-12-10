"""Collect reproducibility metadata for episode manifests."""

from __future__ import annotations

import hashlib
import importlib.metadata
import platform
import subprocess
import sys
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _setup_py_version(repo_root: Path | None = None) -> str:
    root = repo_root or _REPO_ROOT
    setup_path = root / "setup.py"
    if not setup_path.is_file():
        return "1.0.0"
    text = setup_path.read_text(encoding="utf-8")
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("version="):
            value = stripped.split("=", 1)[1].strip().strip(",").strip("\"'")
            if value:
                return value
    return "1.0.0"


def mrf_version() -> str:
    """Installed package version (falls back to setup.py when running from source)."""
    try:
        return importlib.metadata.version("multirecon")
    except importlib.metadata.PackageNotFoundError:
        return _setup_py_version()


def file_sha256(path: Path | str) -> str:
    """SHA256 hex digest of a file."""
    src = Path(path)
    return hashlib.sha256(src.read_bytes()).hexdigest()


def repo_relative_path(path: Path | str, *, repo_root: Path | None = None) -> str:
    """Return a repo-relative path string when possible."""
    root = repo_root or _REPO_ROOT
    resolved = Path(path).resolve()
    try:
        return str(resolved.relative_to(root.resolve()))
    except ValueError:
        return str(resolved)


def _git_commit(repo_root: Path | None = None) -> str | None:
    root = repo_root or _REPO_ROOT
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
            timeout=5,
        )
        if result.returncode == 0:
            return result.stdout.strip() or None
    except (OSError, subprocess.TimeoutExpired):
        pass
    return None


def git_dirty_tree(repo_root: Path | None = None) -> bool:
    """Return True when the git working tree has uncommitted changes."""
    root = repo_root or _REPO_ROOT
    try:
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
            timeout=5,
        )
        if result.returncode == 0:
            return bool(result.stdout.strip())
    except (OSError, subprocess.TimeoutExpired):
        pass
    return False


def git_branch(repo_root: Path | None = None) -> str | None:
    """Current git branch name, if available."""
    root = repo_root or _REPO_ROOT
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
            timeout=5,
        )
        if result.returncode == 0:
            branch = result.stdout.strip()
            return branch or None
    except (OSError, subprocess.TimeoutExpired):
        pass
    return None


def docker_daemon_running() -> bool:
    """Return True when the Docker daemon responds to docker info."""
    try:
        result = subprocess.run(
            ["docker", "info"],
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
        return result.returncode == 0
    except (FileNotFoundError, OSError, subprocess.TimeoutExpired):
        return False


def docker_version() -> str:
    """Best-effort Docker client version for live experiment provenance."""
    try:
        result = subprocess.run(
            ["docker", "version", "--format", "{{.Client.Version}}"],
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except (FileNotFoundError, OSError, subprocess.TimeoutExpired):
        pass
    return "unknown"


def collect_deployment_provenance(
    *,
    compose_path: Path | str | None = None,
) -> dict[str, Any]:
    """Deployment metadata for sim-to-real experiment records."""
    block: dict[str, Any] = {"docker_version": docker_version()}
    if compose_path is not None:
        path = Path(compose_path)
        if path.is_file():
            block["compose_path"] = repo_relative_path(path)
            block["compose_sha256"] = file_sha256(path)
    return block


def nmap_version() -> str:
    """Best-effort Nmap version string for live experiment provenance."""
    try:
        result = subprocess.run(
            ["nmap", "--version"],
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
        if result.returncode == 0 and result.stdout:
            first = result.stdout.splitlines()[0]
            return first.replace("Nmap version ", "").strip()
    except (FileNotFoundError, OSError, subprocess.TimeoutExpired):
        pass
    return "unknown"


def _package_versions() -> dict[str, str]:
    versions: dict[str, str] = {}
    for name in ("numpy", "pyyaml", "scipy"):
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            pass
    return versions


def collect_provenance(*, repo_root: Path | None = None, include_packages: bool = False) -> dict[str, Any]:
    """Best-effort provenance block for episode manifests."""
    block: dict[str, Any] = {
        "mrf_version": mrf_version(),
        "git_commit": _git_commit(repo_root),
        "git_branch": git_branch(repo_root),
        "git_dirty_tree": git_dirty_tree(repo_root),
        "python_version": sys.version.split()[0],
        "platform": platform.system().lower(),
    }
    if include_packages:
        block["package_versions"] = _package_versions()
    return block
