# Edge Case & Vulnerability Catalog

Use this checklist during verification to uncover blind spots in agent-generated implementations.

---

## 1. Universal Boundary & Edge Conditions

### Empty & Nulls
- [ ] Collection with 0 elements (`[]`, `{}`).
- [ ] Empty strings (`""`), strings with only whitespace (`"   "`).
- [ ] Null or None passed to required fields.
- [ ] Missing keys in dictionaries/JSON payloads.

### Numeric Extremes
- [ ] Negative values where positive are expected (e.g. quantity = -1, price = -50.0).
- [ ] Exactly Zero (`0`, `0.0`).
- [ ] Off-by-one at thresholds:
  - If limit is 100: test `99`, `100`, `101`.
- [ ] Floating-point inaccuracies (e.g. `0.1 + 0.2 != 0.3`).

### Strings & Encodings
- [ ] Extra leading/trailing whitespace.
- [ ] Case sensitivity differences (`"Admin"` vs `"admin"`).
- [ ] Unicode, emoji, or non-ASCII characters.

### Time & Concurrency
- [ ] Simultaneous requests with identical timestamps.
- [ ] Clock skew or leap seconds.
- [ ] Expired vs exactly expiring tokens (`now >= expiry` vs `now > expiry`).

---

## 2. Verification Questions to Ask the Developer

1. *"What happens if a user submits this with an empty list or null argument?"*
2. *"If two requests arrive at the exact same millisecond, what ensures state consistency?"*
3. *"Does the test suite assert error types and messages, or does it only check happy paths?"*
4. *"Have we verified the exit codes or CLI help flags?"*
