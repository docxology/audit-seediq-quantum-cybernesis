#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 checks/verify_claims.py "$@"
