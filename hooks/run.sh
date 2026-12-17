#!/bin/sh
# Picks a working Python 3 (the Windows "python3" store stub is skipped) and runs the hook.
DIR="$(cd "$(dirname "$0")" && pwd)"
for PY in python3 python py; do
  if "$PY" -c "import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)" >/dev/null 2>&1; then
    exec "$PY" "$DIR/wf_hook.py" "$@"
  fi
done
exit 0  # no Python: hooks silently disabled
