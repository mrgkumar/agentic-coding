# Drill 5: Acceptance & Edge-Case Verification

**Target Skill**: `@verification-coach`  
**Time Limit**: 12 minutes  
**Runtimes Available**: Python (`python/`) or Node.js (`node/`)

---

## The Challenge

A teammate says:
> *"I just implemented our tiered discount calculator! All the tests pass, so I'm pushing directly to production."*

You run their existing test suite:
- **Python**: `python3 -m unittest exercises/05-acceptance-verification/python/test_discount.py`
- **Node**: `node --test exercises/05-acceptance-verification/node/discount.test.mjs`

Indeed, all 3 existing tests are GREEN!
However, the implementation only tested happy paths. It has severe blind spots around boundary conditions, negative amounts, and floating-point rounding.

**The Disciplined Way**:
Use `@verification-coach` to conduct an adversarial requirements audit:
1. Trace the code against typical retail pricing requirements.
2. Audit the code against the [Edge Case Catalog](../../.agents/skills/verification-coach/references/edge_case_catalog.md).
3. Discover what happens with:
   - Negative subtotal values (e.g. `-50.0`)
   - Exact boundary values (e.g. exactly `$100.00`)
   - Floating-point cent rounding (e.g. `$99.99` with 10% off should be `$89.99`, not `$89.99100000000001`)
4. Add the missing tests, observe them fail, update the implementation, and produce the final `verification_matrix.md` sign-off!

---

## Exercise Instructions

### Option A: Python Track
1. Run the existing tests to confirm they are green:
   ```bash
   python3 -m unittest exercises/05-acceptance-verification/python/test_discount.py
   ```
2. Prompt Antigravity:
   ```text
   @verification-coach
   Review exercises/05-acceptance-verification/python/discount.py and test_discount.py.
   The author claims this is ready for production because all 3 tests pass.
   Perform an adversarial edge-case audit. What boundary conditions, negative inputs, and rounding issues are missing?
   Help me write tests for the uncovered cases and generate a verification matrix.
   ```
3. Implement the missing edge-case tests, see where the current logic breaks, and fix them.

---

### Option B: Node.js Track
1. Run existing tests:
   ```bash
   node --test exercises/05-acceptance-verification/node/discount.test.mjs
   ```
2. Prompt Antigravity:
   ```text
   @verification-coach
   Review exercises/05-acceptance-verification/node/discount.mjs and discount.test.mjs.
   Perform an adversarial verification audit. Help me find missing edge cases and produce a verification matrix.
   ```
3. Add the edge-case tests, patch the calculator, and sign off.
