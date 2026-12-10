#!/usr/bin/env bash
# Single optional entry for MultiRecon. Canonical API remains setup.py console scripts.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

cmd="${1:-}"
shift || true

venv_python() {
  if [[ -x "$ROOT/.venv/bin/python" ]]; then
    echo "$ROOT/.venv/bin/python"
  else
    echo "python3"
  fi
}

activate_hint() {
  echo "Activate with: source .venv/bin/activate" >&2
}

case "$cmd" in
  setup)
    if [[ ! -d .venv ]]; then
      python3 -m venv .venv
    fi
    # shellcheck disable=SC1091
    source .venv/bin/activate
    pip install -U pip
    pip install -e ".[dev,plots,rl]"
    echo "Optional DQN: pip install -e \".[torch]\""
    echo "Next: ./mrf.sh verify-full"
    ;;
  verify)
    "$(venv_python)" -m mrf.console.cli --verify "$@"
    ;;
  verify-full)
    "$(venv_python)" -m mrf.console.cli --verify-full "$@"
    ;;
  run)
    if [[ -x .venv/bin/mrf-run ]]; then
      .venv/bin/mrf-run "$@"
    else
      activate_hint
      "$(venv_python)" -m mrf.experiment.cli "$@"
    fi
    ;;
  train)
    if [[ -x .venv/bin/mrf-train ]]; then
      .venv/bin/mrf-train "$@"
    else
      activate_hint
      "$(venv_python)" -m mrf.rl.cli "$@"
    fi
    ;;
  ""|-h|--help|help)
    cat <<'EOF'
Usage: ./mrf.sh <cmd> [args…]

  setup         Create .venv and pip install -e ".[dev,plots,rl]"
  verify        python -m mrf.console.cli --verify
  verify-full   python -m mrf.console.cli --verify-full
  run …         mrf-run …   (pass-through)
  train …       mrf-train … (pass-through)

Prefer console scripts after setup: mrf-run, mrf-train, multirecon.
EOF
    ;;
  *)
    echo "Unknown cmd: $cmd (try ./mrf.sh help)" >&2
    exit 2
    ;;
esac
