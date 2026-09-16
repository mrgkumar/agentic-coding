# Drill 3: Incremental Implementation (TDD Micro-Steering)

**Target Skill**: `@implementation-coach`  
**Time Limit**: 12 minutes  
**Runtimes Available**: Python (`python/`) or Node.js (`node/`) — pick whichever you prefer!

---

## The Challenge

You need to implement a `ShoppingCart` class that supports:
1. Adding items (`name`, `price`, `quantity`).
2. Calculating the subtotal.
3. Rejecting invalid inputs (negative price or zero/negative quantity).
4. Applying a percentage discount coupon code (e.g. `"SAVE10"` gives 10% off).

**The Trap**: Asking the agent to *"Implement the entire shopping cart with all methods and error handling at once"*.
**The Disciplined Way**: Use `@implementation-coach` to execute the Red-Green-Refactor loop in surgical micro-steps (< 20 lines of code at a time).

---

## Exercise Instructions

### Option A: Python Track
1. Navigate to or inspect `exercises/03-incremental-implementation/python/`.
2. Run the starter test:
   ```bash
   python3 -m unittest exercises/03-incremental-implementation/python/test_cart.py
   ```
   Notice that the first test fails (`NotImplementedError`).
3. Prompt Antigravity:
   ```text
   @implementation-coach
   Let's implement the shopping cart in exercises/03-incremental-implementation/python/.
   Guide me through implementing the first test in test_cart.py using a minimal surgical edit.
   Do not implement coupons or error validation yet—just make test_calculate_subtotal pass!
   ```
4. Run the test to confirm it's green.
5. Move to the next micro-step: Add validation for negative prices. Follow the red-green-refactor loop!

---

### Option B: Node.js Track
1. Navigate to or inspect `exercises/03-incremental-implementation/node/`.
2. Run the starter test:
   ```bash
   node --test exercises/03-incremental-implementation/node/cart.test.mjs
   ```
   Notice that the first test fails.
3. Prompt Antigravity:
   ```text
   @implementation-coach
   Let's implement the shopping cart in exercises/03-incremental-implementation/node/.
   Guide me through making cart.test.mjs pass in micro-steps.
   Make the minimal surgical change to get the first test passing.
   ```
4. Run tests and repeat for each requirement.
