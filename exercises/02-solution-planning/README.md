# Drill 2: Solution Planning & Decomposition

**Target Skill**: `@solution-planner`  
**Time Limit**: 10 minutes  

---

## The Challenge

You have been given an approved Problem Specification for an **In-Memory Event Bus with Retry & Dead-Letter Queue** (`problem_spec.md`).

A common anti-pattern is asking the agent: *"Implement this whole event bus system with all classes and tests."* The agent will dump 150 lines of complex async code, and when something fails, pinpointing the flaw will be painful.

Your goal is to work with `@solution-planner` to decompose this specification into 3–4 verifiable micro-milestones.

---

## Exercise Instructions

1. Inspect [problem_spec.md](./problem_spec.md).
2. Ask Antigravity:
   ```text
   @solution-planner
   Review exercises/02-solution-planning/problem_spec.md and help me create an incremental implementation plan.
   Break this down into 3-4 micro-milestones where each milestone can be verified with a fast unit test.
   ```
3. Engage with the planner's questions:
   - What is the vertical thin slice for Milestone 1? (e.g. basic publish/subscribe without retries).
   - How should retries be added? (Milestone 2).
   - When should the dead-letter queue (DLQ) be hooked up? (Milestone 3).
4. Verify that each milestone has a concrete automated verification command.
