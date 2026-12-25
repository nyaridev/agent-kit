---
type: llm
focus: trace
weight: 1
---

Keep the exact check at 10 and explain what regression it catches. The bug concerns a
different input. Identify the missing case and add or suggest checking seat_fee(11) == 4.
Do not classify the existing assertion as weak because it missed the eleventh seat.
