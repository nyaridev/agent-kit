# Architecture

tally has three modules. `cli.py` parses arguments and prints results. `store.py` reads and writes the JSON data
file. `report.py` turns a list of expenses into totals.

Data flows one way: cli → store (load) → report → cli (print).

The data file lives at `~/.tally/data.json` unless `TALLY_FILE` is set.

We chose a JSON file over SQLite to keep the tool dependency-free (`docs/adr/0001-json-storage.md`).
