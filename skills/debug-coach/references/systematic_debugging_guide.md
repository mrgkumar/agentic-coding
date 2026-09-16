# Systematic Debugging Guide

When working with an AI coding agent, the most dangerous instinct is letting the agent "try something" when a test fails. Agents will happily edit 40 lines of code, breaking 3 other things while masking the real bug.

---

## 1. The 4-Step Scientific Debugging Method

### 1. Reproduce Minimally
- Can you isolate the failure into a single test that runs in under 100 milliseconds?
- If the failure only happens in a complex end-to-end run, extract the inputs into a focused unit test first.

### 2. Formulate Falsifiable Hypotheses
A valid hypothesis has the format:
> *"I believe [function/variable] is [state/value] at line [N] because [reason], which causes [symptom]."*

If your hypothesis cannot be proven false by a single print statement or assertion, it is not specific enough.

### 3. Observe, Don't Guess
Before changing any logic:
- Add a print statement showing:
  - The inputs right before the failing line.
  - The calculated intermediate state.
- Run the test once. Read the printed output.
- Ask: *"Does this support or refute my hypothesis?"*

### 4. Minimal Surgical Fix
- Fix only the specific line or condition identified by the confirmed hypothesis.
- If you find yourself restructuring whole functions or adding try/catch blocks, you haven't found the root cause.

---

## 2. Common Bug Archetypes in Agent-Generated Code

| Archetype | Description | How to Spot |
| :--- | :--- | :--- |
| **Off-By-One / Boundary** | `<` vs `<=`, `0` vs `1` index | Check loop bounds, slices, TTL comparisons |
| **Type Coercion / Equality** | `'1'` vs `1`, `None` vs `False` | Inspect variable types right before comparison |
| **Silent Exception Swallowing** | `except Exception: return default` | Remove broad catch blocks to let real error surface |
| **State Mutation** | Shared mutable default dict/list in params | Inspect whether list/dict persists across calls |
| **Time & Asynchrony** | `Date.now()` / `time.time()` float precision | Inject mock clock or verify time unit (ms vs s) |
