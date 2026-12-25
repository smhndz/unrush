#!/bin/sh
# Find a Python that really runs: on Windows, python3 can be a store shortcut.
here=$(cd "$(dirname "$0")" && pwd)
for py in python3 python py; do
  if "$py" -c "" </dev/null >/dev/null 2>&1; then
    exec "$py" "$here/../skills/unrush/scripts/unrush.py" hook
  fi
done
echo "unrush: Python 3 was not found, so nothing is checked" >&2
exit 1
