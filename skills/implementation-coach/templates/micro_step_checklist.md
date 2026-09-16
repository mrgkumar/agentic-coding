# Micro-Step Progress Checklist

**Current Task**: [1-sentence description of the micro-step]  
**Target Milestone**: [Milestone number & name from implementation plan]  

---

## The Micro-Iteration Loop

- [ ] **1. Test Defined**:
  - Test File: `tests/...`
  - Expected Failure: [e.g. `AssertionError: 0 != 10`]
- [ ] **2. Red Confirmed**:
  - Verification run command executed.
  - Test failed as expected (not due to unhandled syntax/import error).
- [ ] **3. Minimal Surgical Edit**:
  - Target File: `src/...`
  - Lines Changed: `< 30 lines`
  - No unrelated refactoring or speculative logic added.
- [ ] **4. Green Confirmed**:
  - Verification run command executed.
  - Target test passes cleanly.
- [ ] **5. Regression Check**:
  - Entire test suite passes without regressions.
- [ ] **6. Checkpoint**:
  - Ready for git commit / next micro-step.
