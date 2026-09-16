# Implementation Plan: [Feature / Module Name]

**Status**: Proposed / Approved  
**Target Spec**: [Link to problem_spec.md or description]  

---

## 1. Architectural Overview & Design Decisions
- **Approach**: [Brief summary of pattern / design choice]
- **Key Modules**:
  - `module_a`: [Role and responsibility]
  - `module_b`: [Role and responsibility]
- **Tradeoffs Considered**: [Why this approach was chosen over alternatives]

---

## 2. Phased Micro-Milestones

### Milestone 1: Minimal Skeleton & First Test
- **Goal**: Establish the module contract and initial automated test harness.
- **Files Affected**:
  - `[NEW] src/core.py` (or `.mjs`)
  - `[NEW] tests/test_core.py` (or `.test.mjs`)
- **Action**: Write failing test for basic creation/initialization, implement minimal stub.
- **Verification Command**: `python3 -m unittest ...` or `node --test ...`

### Milestone 2: Core Happy-Path Logic
- **Goal**: Implement the primary calculation or state transition.
- **Files Affected**:
  - `[MODIFY] src/core.py`
  - `[MODIFY] tests/test_core.py`
- **Action**: Add happy path assertions and write minimal code to make them pass.
- **Verification Command**: [Exact command]

### Milestone 3: Error Handling & Boundary Defense
- **Goal**: Handle invalid inputs, zero-states, and exceptions.
- **Files Affected**:
  - `[MODIFY] src/core.py`
  - `[MODIFY] tests/test_core.py`
- **Action**: Add negative tests and defensive checks.
- **Verification Command**: [Exact command]

### Milestone 4: Integration / CLI Entrypoint
- **Goal**: Wire core logic to public CLI or API interface.
- **Files Affected**:
  - `[NEW/MODIFY] src/cli.py`
- **Action**: Connect arguments and print formatted output.
- **Verification Command**: [Exact command]

---

## 3. Risk & Rollback Strategy
- What could break existing functionality?
- If milestone N fails, how do we revert or isolate?
