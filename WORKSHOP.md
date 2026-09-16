# Agentic Coding Workshop: The Socratic Coaching Kit
> **Master the Art of Steering AI Coding Agents with Discipline, Rigor, and High Agency**

Welcome to the **Agentic Coding Workshop**! This workbook is your hands-on guide for today's session.

---

## 🎯 The Core Philosophy: Don't Be a Passive Bystander

The biggest mistake developers make with AI coding agents is **delegating agency blindly**:
1. Pasting a 1-line vague request into the chat.
2. Receiving 150 lines of unverified code.
3. Noticing a test or runtime failure.
4. Letting the agent "try something" in a shotgun loop until the code is hopelessly broken.

In this workshop, you will learn to treat the AI agent as a talented junior engineer who needs clear boundaries, phased blueprints, micro-stepping, and systematic verification. You will be coached by **5 specialized Antigravity skills**:

```mermaid
flowchart LR
    A["1. Problem Framer<br/><b>@problem-framer</b>"] --> B["2. Solution Planner<br/><b>@solution-planner</b>"]
    B --> C["3. Implementation Coach<br/><b>@implementation-coach</b>"]
    C --> D["4. Debug Coach<br/><b>@debug-coach</b>"]
    D --> E["5. Verification Coach<br/><b>@verification-coach</b>"]
    C -.->|"Failure"| D
    D -.->|"Fixed"| C
```

---

## ⏱ Workshop Agenda (Fast-Track: 90–120 Minutes)

| Time | Module | Activity | Key Takeaway |
| :--- | :--- | :--- | :--- |
| **00:00 – 00:15** | **Part 1: The Agentic Dilemma** | Briefing & Antigravity overview | Why passive prompting fails; Socratic pair-programming |
| **00:15 – 00:25** | **Drill 1: Problem Framing** | `exercises/01-problem-framing/` | Turn vague 1-liners into testable contracts (`@problem-framer`) |
| **00:25 – 00:35** | **Drill 2: Solution Planning** | `exercises/02-solution-planning/` | Vertical thin slicing & micro-milestones (`@solution-planner`) |
| **00:35 – 00:48** | **Drill 3: Micro-Implementation** | `exercises/03-incremental-implementation/` | TDD micro-steering & the 30-line rule (`@implementation-coach`) |
| **00:48 – 01:00** | **Drill 4: Systematic Debugging** | `exercises/04-systematic-debugging/` | Stop shotgun debugging; hypotheses first (`@debug-coach`) |
| **01:00 – 01:12** | **Drill 5: Acceptance Verification** | `exercises/05-acceptance-verification/` | Adversarial edge-case audit (`@verification-coach`) |
| **01:12 – 01:50** | **Capstone Challenge** | `exercises/capstone/` | Build a Rate Limiter from scratch using all 5 skills |
| **01:50 – 02:00** | **Retrospective & Debrief** | Discussion & Q&A | Bringing these habits into your daily engineering workflow |

---

> [!TIP]
> ### How to Interact with the Coaching Modals (`ask_question`)
> - **1st Option is Always Recommended**: The first choice is the coach's opinionated best practice, prefixed with `(Recommended) ...`. If in doubt, select it to follow the happy path.
> - **Flexible & Collaborative**: You are in the driver's seat! You can select alternate options, multi-select checkboxes, or use the built-in **write-in field**.
> - **Add Context or Chat**: Feel free to use the write-in box to type custom project requirements, challenge an assumption, or chat about architectural tradeoffs. The coach will warmly adapt and incorporate your input.
> - **Demand-Driven Infographics**: The coach uses **compact ASCII infographics + structured bullets** when the response demands visual clarity (e.g. state transitions, hypothesis trees, boundary maps), avoiding clutter on simple follow-ups.

## 🛠 The 5 Coaching Skills Cheat Sheet

### 1. `@problem-framer`
- **When to use**: Whenever starting a new ticket, feature, or ambiguous task.
- **Trigger**: Type `@problem-framer` or describe a problem and ask for requirements framing.
- **Interactive Modals**: The agent will pop up interactive multiple-choice questions (`ask_question`) in the UI to clarify edge cases, error modes, and scope boundaries.
- **Mental Model**: *"What is explicitly out of scope? What are the edge cases?"*
- **Key Artifact**: `problem_spec.md` with explicit acceptance criteria.

### 2. `@solution-planner`
- **When to use**: Once you have a spec and before touching code.
- **Trigger**: Type `@solution-planner` with your problem spec.
- **Interactive Modals**: Uses `ask_question` to resolve architectural tradeoffs, state management, and testing approaches before drafting the plan.
- **Mental Model**: *"How do we slice this so every step is independently verifiable in 5 seconds?"*
- **Key Artifact**: `implementation_plan.md` with micro-milestones and exact test commands.

### 3. `@implementation-coach`
- **When to use**: While implementing code.
- **Trigger**: Type `@implementation-coach` to tackle an active milestone.
- **Interactive Modals**: Challenges oversized diffs via `ask_question` and prompts you for the next micro-step or refactor decision.
- **Mental Model**: *"Write the test -> confirm red -> minimal surgical edit (< 30 lines) -> confirm green."*
- **Key Artifact**: `micro_step_checklist.md`.

### 4. `@debug-coach`
- **When to use**: The moment any test fails or runtime error surfaces.
- **Trigger**: Type `@debug-coach` with the error trace.
- **Interactive Modals**: Formulates hypotheses and asks you via `ask_question` which hypothesis to isolate and test first.
- **Mental Model**: *"Do not edit code yet! What is your hypothesis? Where is the evidence?"*
- **Key Artifact**: `hypothesis_card.md`.

### 5. `@verification-coach`
- **When to use**: When you think the feature is "done".
- **Trigger**: Type `@verification-coach` to audit the implementation.
- **Interactive Modals**: Presents discovered edge-case risks via multi-select `ask_question` modals and requests formal release sign-off.
- **Mental Model**: *"What did we forget? Nulls, zeros, negatives, boundaries, concurrency."*
- **Key Artifact**: `verification_matrix.md`.

---

## 💻 Environment & Runtime Setup

This workshop is **100% zero-dependency**. Choose either runtime:

### Option A: Python (3.9+)
- Runs using built-in `unittest`.
- Run tests:
  ```bash
  python3 -m unittest discover -s exercises/03-incremental-implementation/python -p "test_*.py"
  ```

### Option B: Node.js (18+)
- Runs using built-in `node:test`.
- Run tests:
  ```bash
  node --test exercises/03-incremental-implementation/node/cart.test.mjs
  ```

---

## 📝 Hands-On Drills Walkthrough

### Drill 1: Problem Framing (`exercises/01-problem-framing/`)
- Lead's prompt: *"Hey, can you quickly whip up a log cleanup tool? It needs to delete old log files from our servers so disks don't fill up."*
- **Your Mission**: Invoke `@problem-framer`. Challenge the ambiguity. What about `--dry-run`? What about file age thresholds? Output a crisp `problem_spec.md`.

### Drill 2: Solution Planning (`exercises/02-solution-planning/`)
- Input: An approved spec for an In-Memory Event Bus with Retries and a Dead-Letter Queue.
- **Your Mission**: Invoke `@solution-planner`. Reject the temptation to build everything in one go. Decompose into 3 verifiable vertical slices.

### Drill 3: Incremental Implementation (`exercises/03-incremental-implementation/`)
- Starter files: Shopping Cart (`python/` or `node/`).
- **Your Mission**: Invoke `@implementation-coach`. Get the first test passing with a minimal 5-line change. Notice how the coach keeps your diff laser-focused.

### Drill 4: Systematic Debugging (`exercises/04-systematic-debugging/`)
- Starter files: TTL Cache (`python/` or `node/`).
- **Your Mission**: A test is failing! Resist the urge to let the agent guess. Invoke `@debug-coach`. State a hypothesis, verify time units with a print statement, and fix the 1-line root cause.

### Drill 5: Acceptance Verification (`exercises/05-acceptance-verification/`)
- Starter files: Discount Calculator (`python/` or `node/`).
- **Your Mission**: All happy-path tests pass! But is it production-ready? Invoke `@verification-coach` to audit boundaries, negatives, and floating-point cents.

---

## 🏆 Capstone Challenge: Token Bucket Rate Limiter (`exercises/capstone/`)

Now assemble everything you learned into one end-to-end mission:
- **Raw Request**: *"Build a rate limiter utility using the token bucket algorithm so our service can throttle excessive user requests."*
- Follow all 5 stages in order:
  1. `@problem-framer` -> Create `problem_spec.md`
  2. `@solution-planner` -> Create `implementation_plan.md`
  3. `@implementation-coach` -> Micro-implement bucket state and refill logic
  4. `@debug-coach` -> Isolate any clock or token calculation failures
  5. `@verification-coach` -> Audit burst exhaustion, isolation, and produce sign-off

---

## 💡 Top 5 Anti-Patterns to Avoid Forever

1. **The Novel Prompt**: Writing a 500-word prompt trying to explain everything upfront instead of using Socratic decomposition.
2. **The "Fix It" Trap**: Pasting an error message and saying "fix this" without reading the stack trace or forming a hypothesis.
3. **The Monster Commit**: Accepting an agent edit that touches 6 files and 200 lines without running tests.
4. **The False Victory**: Declaring success because the happy-path test passed once.
5. **Context Pollution**: Keeping a messy, failed conversation going for 40 turns instead of checkpointing and clearing context.
