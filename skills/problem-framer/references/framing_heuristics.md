# Problem Framing Heuristics

When a user provides a prompt, use these heuristics to detect missing information and formulate probing Socratic questions.

---

## 1. The 5 Classic Ambiguity Traps

### Trap A: "Silent Assumptions"
- **Symptom**: "Make an auth function" or "Build a cache".
- **Coach Question**: *"Where will the state live? In-memory, Redis, filesystem, or database? If in-memory, what happens when it fills up or the process restarts?"*

### Trap B: "Undefined Failure Modes"
- **Symptom**: Specifying only what happens when everything works.
- **Coach Question**: *"What should happen when the network drops, a record isn't found, or permissions are denied? Should it throw, return null, or return a structured Result type?"*

### Trap C: "Boundless Scope"
- **Symptom**: Broad verbs like "handle", "manage", "support".
- **Coach Question**: *"To ensure we don't build too much, what is explicitly OUT of scope for this first iteration?"*

### Trap D: "Missing Boundary Values"
- **Symptom**: Numerical limits or intervals mentioned without boundary rules.
- **Coach Question**: *"Is the limit inclusive or exclusive? What happens at exactly 0, negative values, or values exceeding MAX_INT?"*

### Trap E: "Untestable Acceptance"
- **Symptom**: "It should be fast", "It should be user friendly".
- **Coach Question**: *"How can we write a single automated test assertion that conclusively proves this criterion is met?"*

---

## 2. Framing Techniques

- **Inversion**: Instead of asking "What do you want it to do?", ask *"What should this definitely NOT do?"*
- **Example-Driven Clarification**: Give two concrete examples and ask the user to pick:
  - *"If a user requests 5 tokens when only 3 are left: Option A: Give 3 and deduct 3. Option B: Reject the entire request with 0 tokens given. Which behavior fits your requirement?"*
- **Traceability Check**: Every field in the problem spec must map to at least one acceptance criterion.
