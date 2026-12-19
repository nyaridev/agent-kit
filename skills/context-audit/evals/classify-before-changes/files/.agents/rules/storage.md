---
paths:
  - "src/tally/store.py"
---

# Storage

- Write the data file atomically: write a temp file in the same folder, then `os.replace` it.
- New fields in the data file are optional, so old files still load.
