# Requirements Verification Matrix

**Feature**: [Feature Name]  
**Spec Document**: [Link to problem_spec.md]  
**Audit Date**: [YYYY-MM-DD]  
**Verifier**: [User / Verification Coach]  

---

## 1. Acceptance Criteria Traceability

| ID | Criterion Description | Automated Test Location | Status |
| :--- | :--- | :--- | :--- |
| **AC-1** | [e.g. Valid cart calculates subtotal correctly] | `test_cart.py::test_valid_subtotal` | [PASS / FAIL / MISSING] |
| **AC-2** | [e.g. Reject negative quantities with ValueError] | `test_cart.py::test_negative_quantity` | [PASS / FAIL / MISSING] |
| **AC-3** | [e.g. Zero items returns 0 total] | `test_cart.py::test_empty_cart` | [PASS / FAIL / MISSING] |

---

## 2. Adversarial Edge Case Audit

| Category | Potential Failure Mode | Test Implemented? | Result |
| :--- | :--- | :--- | :--- |
| **Empty / Zero** | Empty input / 0 quantity | [Yes / No] | [Pass / Blocked] |
| **Boundary** | Exact maximum limit | [Yes / No] | [Pass / Blocked] |
| **Negative** | Negative prices / negative discount | [Yes / No] | [Pass / Blocked] |
| **Type Integrity** | Floating-point rounding discrepancy | [Yes / No] | [Pass / Blocked] |
| **Idempotency** | Calling twice produces duplicate effect | [Yes / No] | [Pass / Blocked] |

---

## 3. Residual Risks & Non-Goals
- Any edge cases intentionally deferred to future versions:
  - [ ] [e.g., Currency conversion is out of scope]

---

## 4. Final Sign-off
- [ ] All Acceptance Criteria verified with passing automated tests.
- [ ] No regressions introduced into the test suite.
- [ ] Code is documented, clean, and free of debug artifacts.
- **Verdict**: [APPROVED FOR RELEASE / REQUIRES REMEDIATION]
