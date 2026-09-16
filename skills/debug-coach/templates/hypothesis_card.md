# Debugging Hypothesis Card

**Bug Title**: [Short summary of the bug/failure]  
**Date / Status**: [Investigating / Verified / Resolved]  

---

## 1. Symptom & Failure Report
- **Failing Command / Test**: `[e.g., python3 -m unittest tests/test_cache.py]`
- **Error Message / Stack Trace**:
  ```text
  [Paste raw error or assertion failure here]
  ```
- **Expected Outcome**: [What the test/user expected]
- **Actual Outcome**: [What was observed]

---

## 2. Hypotheses Under Test

### Hypothesis 1
- **Theory**: [Specific explanation of why the state or logic failed]
- **Test / Verification Method**: [Print statement, breakpoint, or isolated test]
- **Evidence / Result**: [Confirmed / Falsified]

### Hypothesis 2 (if applicable)
- **Theory**: [Alternative explanation]
- **Test / Verification Method**: [Test/inspection]
- **Evidence / Result**: [Confirmed / Falsified]

---

## 3. Root Cause Analysis
- **Root Cause**: [Explain the fundamental defect in logic, state, or contract]
- **Why It Happened**: [Off-by-one, type mismatch, mutation, timing, missing edge case]

---

## 4. Surgical Fix & Regression Verification
- **File(s) Modified**: `[path/to/file:Lxx]`
- **Diff Summary**: [1–5 lines changed]
- **Verification Result**:
  - [ ] Target failing test passes
  - [ ] Full test suite passes cleanly
  - [ ] Temporary debug prints removed
