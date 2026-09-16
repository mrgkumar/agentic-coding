# Drill 4: Systematic Debugging (Hypothesis-Driven)

**Target Skill**: `@debug-coach`  
**Time Limit**: 12 minutes  
**Runtimes Available**: Python (`python/`) or Node.js (`node/`)

---

## The Challenge

You have a `TTLCache` class that stores key-value pairs with a time-to-live (TTL) in seconds.
When running the test suite, one of the tests fails:
- `test_expired_entry_is_evicted`: Entry is expected to expire after 2.5 seconds, but `cache.get("session")` still returns the value instead of `None` / `undefined`!

**The Anti-Pattern (Shotgun Debugging)**:
Letting an AI agent make random edits across the file, rewriting the get/set logic, changing operators, or guessing without reading the error.

**The Disciplined Way**:
Use `@debug-coach` to follow the scientific method:
1. State the exact expected vs actual result.
2. Formulate 1–2 testable hypotheses (e.g. time units mismatch, comparison operator).
3. Inspect state with minimal print statements to confirm the hypothesis.
4. Apply the single-line surgical fix and verify tests pass.

---

## Exercise Instructions

### Option A: Python Track
1. Run the test to observe the failure:
   ```bash
   python3 -m unittest exercises/04-systematic-debugging/python/test_cache.py
   ```
   Notice: `AssertionError: 'user_123' is not None`.
2. Prompt Antigravity:
   ```text
   @debug-coach
   A test in exercises/04-systematic-debugging/python/test_cache.py is failing.
   Guide me through diagnosing this systematically.
   Do not modify the source code yet—help me formulate hypotheses first and inspect the values.
   ```
3. Follow the coach's steps to inspect `expires_at` vs current clock.
4. Apply the surgical 1-line fix and run the test suite again.

---

### Option B: Node.js Track
1. Run the test:
   ```bash
   node --test exercises/04-systematic-debugging/node/cache.test.mjs
   ```
   Notice the failing test assertion.
2. Prompt Antigravity:
   ```text
   @debug-coach
   A test in exercises/04-systematic-debugging/node/cache.test.mjs is failing.
   Guide me through hypothesis-driven debugging to locate and fix the root cause.
   ```
3. Inspect, hypothesize, surgically fix, and re-verify.
