# Decomposition Patterns for Agentic Pair Programming

Breaking down a problem when working with an AI coding agent requires different instincts than human-only planning. Use these patterns to keep agent context tight and verify continuously.

---

## 1. The Core Slicing Patterns

### Pattern A: Vertical Thin Slice (Preferred)
- **Concept**: Implement a tiny slice of functionality end-to-end (from interface to core logic) for a single use case before broadening.
- **Why it works with Agents**: Keeps the prompt context focused. The agent only has to hold one flow in memory at a time.
- **Example**: In a rate limiter, implement `allow_request()` for a single user ID before adding window resets, storage backends, or CLI commands.

### Pattern B: Strangler Fig / Scaffolding First
- **Concept**: Write the interface signature and test assertions first. Return a static or hardcoded stub. Verify the test runs and fails as expected. Then implement the real logic.
- **Why it works with Agents**: Prevents hallucinated function signatures. It locks down the contract before the agent writes 50 lines of code.

### Pattern C: Functional Core, Imperative Shell
- **Concept**: Separate pure calculations (no I/O, no time, no filesystem) from the impure orchestration (reading files, system time, CLI flags).
- **Why it works with Agents**: Pure logic can be unit-tested without mocks, fixtures, or network setup. The agent can write rock-solid tests instantly.

---

## 2. Red Flags in Implementation Plans

| Red Flag | Danger | Better Alternative |
| :--- | :--- | :--- |
| "Implement all classes first" | Context explosion, unverified interfaces | Build class 1 with test 1 first |
| "Refactor the entire module" | Massive diff, broken existing tests | Incremental extraction step-by-step |
| Milestone lacking test command | "Looks right" fallacy | Every milestone has an exact runnable test command |
| Milestone modifying >3 files | Hard to localize regressions | Limit milestone to 1–2 files maximum |
