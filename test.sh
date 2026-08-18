#!/bin/bash
# Read-only validation for an already prepared development environment.

set -euo pipefail

REPO_ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
export PYTHONDONTWRITEBYTECODE=1

python -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)'
python -m agent_reach.cli version
pytest "$REPO_ROOT/tests" -q
