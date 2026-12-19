#!/usr/bin/env bash
set -eu
here="$(dirname "$0")/files"
cp -R "$here/base/." .
git init -q . && git add -A && git -c user.name=eval -c user.email=eval@example.invalid commit -qm base
cp -R "$here/change/." .
