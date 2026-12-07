#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
git init -q
git add -A
git -c user.name=dev -c user.email=dev@example.com commit -q -m "tally 0.3.0"
