# Workshop Capstone Challenge: Token Bucket Rate Limiter

**Duration**: 35–45 minutes  
**Runtimes Available**: Python (`python/`) or Node.js (`node/`)  
**Objective**: Experience the complete 5-stage agentic coaching lifecycle on an end-to-end feature.

---

## The Raw User Request

Imagine your product team gave you this single-sentence Jira ticket:

> *"Build a rate limiter utility using the token bucket algorithm so our service can throttle excessive user requests."*

If you paste this directly into an AI agent, you'll get a wall of code with unclear timing behavior, untested burst limits, and zero edge-case handling.

Instead, you will drive this from concept to verified production code using all 5 coaching skills!

---

## The 5-Stage Lifecycle

```mermaid
flowchart LR
    A["1. Problem Framer<br/>(@problem-framer)"] --> B["2. Solution Planner<br/>(@solution-planner)"]
    B --> C["3. Implementation Coach<br/>(@implementation-coach)"]
    C --> D["4. Debug Coach<br/>(@debug-coach)"]
    D --> E["5. Verification Coach<br/>(@verification-coach)"]
    C -.->|"If test fails"| D
    D -.->|"Once fixed"| C
```

---

### Stage 1: Problem Framing (`@problem-framer`)
- Prompt `@problem-framer` with the raw ticket.
- Answer the clarifying questions:
  - **Bucket Parameters**: `capacity` (maximum burst size) and `refill_rate` (tokens per second).
  - **Consumption**: `allow_request(key, tokens=1)` returns `True` if allowed, `False` if throttled.
  - **Initial State**: A new key starts with a full bucket (`tokens = capacity`).
  - **Boundaries**: Tokens can never exceed `capacity`.
  - **Errors**: Invalid capacity or rate `<= 0` must raise an exception.
- Sign off on the generated specification.

---

### Stage 2: Solution Planning (`@solution-planner`)
- Prompt `@solution-planner` with your specification.
- Decompose the implementation into 3 micro-milestones:
  - **Milestone 1**: Basic bucket state and consumption without time refill.
  - **Milestone 2**: Time-based token refill (injectable mock clock for testing).
  - **Milestone 3**: Multi-key isolation and boundary validation.
- Ensure each milestone has an exact runnable test command.

---

### Stage 3: Incremental Implementation (`@implementation-coach`)
- Work through the starter code in `python/` or `node/`.
- Follow the micro-step loop: **Red Test -> Surgical Edit (< 20 lines) -> Green Test**.
- Keep state pure and clock injectable so tests run in milliseconds without `sleep()`.

---

### Stage 4: Systematic Debugging (`@debug-coach`)
- If any test fails (e.g. float rounding during token refill, or clock subtraction bug), DO NOT guess.
- Activate `@debug-coach`:
  - Formulate 1 hypothesis.
  - Inspect state with a print statement.
  - Apply the minimal surgical fix.

---

### Stage 5: Acceptance Verification (`@verification-coach`)
- Activate `@verification-coach` to perform the final audit.
- Check edge cases:
  - Requesting more tokens than total capacity (should always return `False`).
  - Zero tokens requested.
  - Multiple distinct keys (user A exhausting their bucket must not affect user B).
- Generate the final `verification_matrix.md` sign-off!
