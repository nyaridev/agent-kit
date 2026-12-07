#!/usr/bin/env bash
set -eu
here="$(cd "$(dirname "$0")" && pwd)/files"
mkdir repo run
cd repo
cp -R "$here/base/." .
git init -q
git add -A
git -c user.name=dev -c user.email=dev@example.com commit -q -m "tally 0.3.0"
cp -R "$here/budget/." .
git add -A
git -c user.name=dev -c user.email=dev@example.com commit -q -m "Add tally budget: list categories over their monthly budget"
