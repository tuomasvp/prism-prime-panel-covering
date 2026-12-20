#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
if command -v sha256sum >/dev/null 2>&1; then
  sha256sum -c SHA256SUMS
else
  shasum -a 256 -c SHA256SUMS
fi
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
replay() {
  local suite="$1" script="$2" log="$3"
  (cd "replays/$suite" && python3 "$script") > "$out/$suite"
  cmp "replays/$suite/$log" "$out/$suite"
  echo "[PASS] $suite"
}
replay arithmetic_covering verify.py audit.txt
replay barrier Prism_Barrier_Replay.py expected.txt
replay frontiers Prism_Frontiers_Check.py audit.txt
replay odds Prism_Odds_Check.py audit.txt
(cd replays/transport && python3 verify.py) > "$out/transport"
# The transport verifier checks assertions internally. Quadrature diagnostics
# can vary by a few floating-point units between NumPy builds.
python3 - "$out/transport" <<'PY'
import math, pathlib, re, sys
expected = pathlib.Path('replays/transport/audit.txt').read_text().splitlines()
observed = pathlib.Path(sys.argv[1]).read_text().splitlines()
if len(expected) != len(observed):
    raise SystemExit('Transport log length mismatch')
pattern = re.compile(r'(.*quadrature error )([^ ]+)( bound .*)')
for number, (a, b) in enumerate(zip(expected,observed),1):
    if a == b:
        continue
    x, y = pattern.fullmatch(a), pattern.fullmatch(b)
    if not (x and y and x[1] == y[1] and x[3] == y[3] and
            math.isclose(float(x[2]),float(y[2]),rel_tol=0,abs_tol=1e-14)):
        raise SystemExit(f'Transport log mismatch at line {number}: {a!r} vs {b!r}')
    print(f'[INFO] Transport quadrature, line {number}: {x[2]} vs {y[2]}')
PY
echo "[PASS] transport"
echo "All five replay suites passed."
