#!/bin/sh
# Run the entry program the way the grader does (python3 -P -s main.py).
exec python3 -P -s "$(dirname "$0")/main.py"
