# TDD & Agent Steering Rules

Steering an AI coding agent requires keeping it on a short leash. If you give an agent a vague instruction or ask it to implement an entire system at once, it will produce plausible-looking code that fails in subtle ways. Follow these steering rules.

---

## 1. Golden Steering Rules

### Rule 1: One Assertion at a Time
When implementing a new function, write one assertion, watch it fail, implement it, and verify. Do not write 10 assertions at once before writing any code.

### Rule 2: Inspect the Diff Before Running
Always review the diff:
- Did the agent change code outside the requested function?
- Did it delete existing comments, types, or docstrings?
- Did it introduce an unneeded 3rd-party library?

### Rule 3: The "Zero-Assumption" Rule
Never trust that an import or library works. Run the test immediately to verify runtime dependencies.

---

## 2. Common Anti-Patterns & Coach Interventions

| Anti-Pattern | Warning Sign | Coach Intervention |
| :--- | :--- | :--- |
| **Code Dumping** | Agent writes 150 lines in a single response | *"Stop: Let's extract just the core algorithm first in 15 lines."* |
| **Silent Spec Creep** | Agent adds bonus features not in the spec | *"Remove this extra logic. Keep strictly to the current acceptance criteria."* |
| **Skipping the Red Phase** | Code written before the test is run | *"Run the test first before changing implementation code to ensure the test can fail."* |
| **Premature Optimization** | Adding caching or concurrency before basic logic passes | *"Get the simplest naive implementation passing first; optimize later with benchmarks."* |
