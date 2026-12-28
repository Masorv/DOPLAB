import math
import os
import subprocess
import sys

exe = './solution.exe' if os.name == 'nt' else './solution'
cases = [
    ('220 30 0.65 50 280 0.01', 200.238447513529),
    ('100 10 0.5 60 30 0.02', 93.463310535085),
    ('120 5 0.2 25 90 0', 120.0),
]

for data, expected in cases:
    try:
        p = subprocess.run([exe], input=data + '\n', capture_output=True,
                           text=True, timeout=3)
    except subprocess.TimeoutExpired:
        sys.exit(f'Input: {data}, expected: {expected}, actual: timeout')
    actual = p.stdout.strip()
    print(f'Input: {data}, expected: {expected}, actual: {actual!r}, exit: {p.returncode}')
    try:
        ok = math.isclose(float(actual), expected, rel_tol=0, abs_tol=1e-6)
    except ValueError:
        ok = False
    if p.returncode or not ok:
        print(p.stderr)
        sys.exit(1)
