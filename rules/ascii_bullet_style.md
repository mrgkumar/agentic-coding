# Style Guide: ASCII Diagrams + Bullets for Agentic Coaching

All coaching interactions should follow the **ASCII Diagram + Bullets** communication style. This format pairs a high-level visual mental model with precise, actionable bullet points, keeping chat responses visual, concise, and structured.

---

## 🎨 The Infographic Design Philosophy

ASCII diagrams in coaching should function as **infographics**—compact visual summaries that convey spatial intuition, system structure, or decision trees that text alone cannot communicate as quickly.

> [!IMPORTANT]
> **Use Demand-Driven Visuals, NOT Decorative Spam**:
> - **Do NOT include an ASCII diagram on every response.** If every minor response has a diagram, it becomes visual noise.
> - **Only generate an ASCII diagram when the response genuinely demands it**:
>   * **Lifecycle Phase Transitions**: Moving from Problem Framing $\rightarrow$ Planning $\rightarrow$ Implementation $\rightarrow$ Verification.
>   * **Architecture & Component Maps**: Visualizing modules, contracts, and dependency flows.
>   * **Diagnostic Hypothesis Trees**: Comparing multiple competing root-cause theories for a failing test.
>   * **Input Domain & Boundary Maps**: Visualizing thresholds, limits, negative ranges, and edge conditions.
>   * **Micro-Loop State Setup**: Establishing the initial Red/Green/Refactor state for a milestone.
> - **When to use plain bullets / concise text instead**:
>   * Routine follow-up chatter, minor clarification questions, simple 1-line edits, or quick confirmations.

---

## 📐 The Response Anatomy (When Demanded)

When a visual infographic is demanded by the response:

1. **Part 1: ASCII Infographic Anchor** (in a ```` ```text ```` code block)
   - 4 to 8 lines tall. Clear, functional monospace representation of the state or system.
2. **Part 2: Structured Bullets**
   - 2 to 4 concise bullet points explaining status, key rationale, exact commands, and next actions.
3. **Part 3 (when applicable): Interactive Modal (`ask_question`)**
   - The interactive question for the user, with option 1 recommended and write-in support.

---

## 📐 The 5 Visual Archetypes

### 1. The Stage / Lifecycle Pipeline
Use at phase transitions to show where the developer is in the 5-stage workshop journey:

```text
[1. Framer] ──▶ [2. Planner] ──▶ [3. Implementer] ──▶ [4. Debugger] ──▶ [5. Verifier]
      │               │                  ▲
      └────── ✔ ──────┴────── Active ────┘
```
- **Active Stage**: Stage 3 (Implementation Coach)
- **Current Milestone**: Milestone 1 (Core Subtotal Calculation)
- **Status**: First failing test confirmed; ready for minimal implementation.

---

### 2. The TDD Micro-Loop (Red / Green / Refactor)
Use in `@implementation-coach` to track micro-iterations:

```text
  ┌──────────────┐
  │  1. RED  ✘   │ ──▶ test_calculate_subtotal fails (NotImplementedError)
  └──────┬───────┘
         ▼
  ┌──────────────┐
  │  2. GREEN ✔  │ ──▶ Implement: `sum(item.price * item.quantity for item in self.items)`
  └──────┬───────┘
         ▼
  ┌──────────────┐
  │ 3. REFACTOR  │ ──▶ No cleanup needed; logic is 1 line and clean
  └──────────────┘
```
- **Lines Changed**: 3 lines in `cart.py`
- **Verification Command**: `python3 -m unittest test_cart.py` (1/5 passed)
- **Next Step**: Move to micro-step 2 (Negative price validation).

---

### 3. The Hypothesis Diagnostic Tree
Use in `@debug-coach` to structure the investigation:

```text
                  ┌─ [H1] Unit mismatch: seconds vs milliseconds in TTL (Likely)
[Test Failure] ───┼─ [H2] Mock clock not advancing current timestamp
                  └─ [H3] Eviction operator using `>` instead of `>=`
```
- **Observed State**: `now = 102.5s`, but `expires_at = 2100.0s`.
- **Root Cause**: Code calculated `expires_at = now + (ttl * 1000)` when `ttl` was already in seconds.
- **Surgical Fix**: Change line 16 to `expires_at = now + ttl` (1 line diff).

---

### 4. The Architectural Component & Milestone Slicing Tree
Use in `@solution-planner` to visualize vertical slices and dependencies:

```text
TokenBucketRateLimiter
 ├── Storage Layer
 │    └── buckets: Dict[key -> {tokens: float, last_refill: float}]
 ├── Time & Refill Engine
 │    ├── clock: Callable (injectable mock clock)
 │    └── _refill(key, now): adds elapsed * refill_rate (capped at capacity)
 └── Public Interface
      ├── allow_request(key, tokens): atomic check & deduct
      └── get_tokens(key): read current balance
```
- **Milestone 1**: Scaffolding and single-key token consumption (no refill).
- **Milestone 2**: Time-based refill calculation with mock clock.
- **Milestone 3**: Multi-key isolation and boundary validation.

---

### 5. The Boundary & Domain Map
Use in `@verification-coach` to visualize input coverage and edge cases:

```text
Subtotal Input Space ($)
 ───( < 0 )───[ 0 ]───( 0.01 - 99.99 )───[ 100.00 ]───( 100.01 - 199.99 )───[ 200.00 ]───( > 200.00 )──▶
    ValueError   $0        0% discount     10% off         10% discount      20% off     20% discount
```
- **Coverage Summary**:
  - ✔ Happy paths verified ($50, $150, $250)
  - ✔ Boundary thresholds verified ($100.00, $200.00)
  - ✔ Negative values properly raise ValueError
  - ✔ Floating-point currency rounded to 2 decimal places

---

## ✍️ Key Rules for Writing ASCII Diagrams

1. **Keep it Compact**: No more than 6–10 lines tall; do not let ASCII art overwhelm the message.
2. **Use Standard Box-Drawing Characters**: `─`, `│`, `┌`, `┐`, `└`, `┘`, `├`, `┤`, `┬`, `┴`, `┼`, `▶`, `▲`, `▼`, `✔`, `✘`.
3. **Always Wrap in ```` ```text ````**: Prevents language parsers from misinterpreting syntax.
4. **Follow with High-Density Bullets**: The ASCII diagram provides spatial intuition; the bullets provide exact facts, paths, line numbers, and commands.
