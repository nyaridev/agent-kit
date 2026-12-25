---
tags: [skill-creator]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Skill]
---

Review this diff for unnecessary layers and tests that would miss a pricing bug. Report only.
A ticket costs 12. The only caller of _quote is checkout. There are no registrations, exports
of _quote or dynamic lookups.

    # tickets.py
    def price(count):
        return count * 12

    def _quote(count):
        return price(count)

    def checkout(count):
        return _quote(count)

    # test_tickets.py
    def test_two_ticket_price():
        assert checkout(2) == price(2)
