# Facilitator Guide: Agentic Coding Workshop
> **Instructor Blueprint, Pacing Guidelines, Talking Points, & Solution Keys**

This guide provides everything you need to run an engaging, high-impact 90–120 minute workshop teaching engineers how to steer AI coding agents effectively with Antigravity.

---

## 🕒 Timing & Session Blueprint (90–120 Min)

```text
[00:00 - 00:15] 15 min | Opening Briefing & The "Vibe Coding" Trap
[00:15 - 00:25] 10 min | Drill 1: Problem Framing (@problem-framer)
[00:25 - 00:35] 10 min | Drill 2: Solution Planning (@solution-planner)
[00:35 - 00:48] 13 min | Drill 3: Incremental Implementation (@implementation-coach)
[00:48 - 01:00] 12 min | Drill 4: Systematic Debugging (@debug-coach)
[01:00 - 01:12] 12 min | Drill 5: Acceptance Verification (@verification-coach)
[01:12 - 01:50] 38 min | Capstone Challenge: Rate Limiter
[01:50 - 02:00] 10 min | Debrief, Retrospective & Takeaways
```

---

## 🎤 Part 1: Opening Briefing (15 min)

### Core Theme: Moving from "Vibe Coding" to "Disciplined Engineering"
- **The Hook**: Ask the room: *"How many people have asked an AI agent to fix a bug or add a feature, and after 5 turns the code is 10 times more broken than when you started?"* (Almost every hand will go up).
- **The Diagnosis**:
  - LLMs are eager-to-please, autocomplete engines with massive context windows.
  - When given an underspecified prompt, they **hallucinate assumptions**.
  - When asked to write large blocks of code, they **amplify errors exponentially**.
  - When given a vague error message ("it failed"), they perform **shotgun debugging**—guessing randomly instead of inspecting state.
- **The Solution: Socratic Agentic Coaching**:
  - We don't want agents to replace our critical thinking; we want agents to augment our execution.
  - By structuring the lifecycle into 5 stages (Framer -> Planner -> Implementer -> Debugger -> Verifier), we turn chaos into predictable, production-grade output.
- **Interactive UI Modals (`ask_question`)**:
  - Antigravity's coaching skills use the built-in `ask_question` tool.
  - Instead of passive text streams, participants will see interactive modals pop up in their chat interface with selectable options and write-in fields.
  - **1st Option is Recommended**: The first choice is always the coach's opinionated best practice, keeping beginner attendees moving fast.
  - **Encourage Dialogue & Write-ins**: Remind attendees that they are not restricted to the radio buttons—they can use the write-in field to add custom context, challenge assumptions, or chat about tradeoffs. The coach responds flexibly to whatever they write!
  - This keeps engagement high, guides decision-making, and prevents attendees from getting stuck.
- **Demand-Driven Infographics + Bullets Presentation Style**:
  - The skills act as visual infographics only when the response demands it (e.g. system architecture, diagnostic hypothesis trees, boundary maps, or milestone transitions), while staying lean on routine chatter.
  - Point this out to attendees: an agent shouldn't spam diagrams on every response; visual anchors should be functional infographics that simplify complex state.

---

## 🏃 Facilitating the Drills (Step-by-Step)

### Drill 1: Problem Framing (`exercises/01-problem-framing/`)
- **Participant Task**: Feed the vague log cleaner prompt into `@problem-framer`.
- **Facilitator Watchpoint**:
  - Watch for participants who just reply "yes" to everything.
  - Prompt them: *"Make sure you ask the coach to include a `--dry-run` flag and specify what happens when file permissions are denied."*
- **Success Outcome**: A clean `problem_spec.md` with explicit non-goals.

### Drill 2: Solution Planning (`exercises/02-solution-planning/`)
- **Participant Task**: Convert the Event Bus spec into a 3-stage plan using `@solution-planner`.
- **Facilitator Watchpoint**:
  - Ensure participants notice the **verification commands**. If an agent generates a plan without a test command for each step, remind them to ask: *"What command verifies this step?"*
- **Success Outcome**: An `implementation_plan.md` broken into thin vertical slices.

### Drill 3: Incremental Implementation (`exercises/03-incremental-implementation/`)
- **Participant Task**: Implement the shopping cart with `@implementation-coach`.
- **Facilitator Watchpoint**:
  - The temptation here is to say "implement all methods in cart.py".
  - Intercept them: *"No! Let the coach guide you to make only `test_calculate_subtotal` pass first in under 10 lines of code. Run the test immediately."*
- **Success Outcome**: Clean passing tests with micro-commits. Reference solution in `solutions/03-incremental-implementation/`.

### Drill 4: Systematic Debugging (`exercises/04-systematic-debugging/`)
- **Participant Task**: Diagnose the failing test in `TTLCache` using `@debug-coach`.
- **Facilitator Watchpoint**:
  - Most people will see the failure and immediately edit `is_expired()` or `get()`.
  - Say: *"Hold your hands off the keyboard! What does `@debug-coach` say? What is your hypothesis? What are the time units?"*
- **Aha! Moment**: The coach helps them realize `ttl * 1000` is multiplying seconds by 1000 when the clock is already in seconds. Fixing it is a single-line change. Reference solution in `solutions/04-systematic-debugging/`.

### Drill 5: Acceptance Verification (`exercises/05-acceptance-verification/`)
- **Participant Task**: Audit the "working" discount calculator using `@verification-coach`.
- **Facilitator Watchpoint**:
  - All existing tests are green! Ask: *"Why isn't this ready for production?"*
  - Watch participants discover negative price vulnerabilities and floating point cent rounding errors.
- **Success Outcome**: Added edge-case tests, patched code, and `verification_matrix.md`. Reference solution in `solutions/05-acceptance-verification/`.

---

## 🏆 Facilitating the Capstone Challenge (38 min)

- **The Goal**: In-memory Token Bucket Rate Limiter (`exercises/capstone/`).
- **Timing Pacing**:
  - *Minutes 0–8*: Frame the problem (`@problem-framer`) -> define `capacity`, `refill_rate`, `allow_request(key, tokens=1)`.
  - *Minutes 8–15*: Plan the milestones (`@solution-planner`) -> 1. Basic bucket, 2. Time refill, 3. Multi-key isolation.
  - *Minutes 15–28*: Implement with `@implementation-coach` using the injectable mock clock.
  - *Minutes 28–34*: Debug any timing/float issues with `@debug-coach`.
  - *Minutes 34–38*: Final adversarial audit with `@verification-coach`.
- **Reference Solution**: Full working reference implementations with tests exist in:
  - Python: `solutions/capstone/python/`
  - Node.js: `solutions/capstone/node/`

---

## 🎓 Closing Debrief & Discussion (10 min)

### Key Questions to Ask the Room
1. *"How did steering with `@implementation-coach` feel compared to letting an agent dump a whole file?"*
2. *"Did `@debug-coach` save you time by preventing shotgun edits?"*
3. *"How can you use `.agents/skills/` in your actual daily work or team repositories?"*

### Parting Gift to Attendees
- Explain that the `.agents/skills/` directory in this repo can be copied directly into any git repo they work on, and Antigravity will automatically pick up the skills for their team!
