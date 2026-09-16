# Drill 1: Problem Framing

**Target Skill**: `@problem-framer`  
**Time Limit**: 10 minutes  

---

## The Challenge

You received a Slack message from your engineering lead with the following vague request:

> *"Hey, can you quickly whip up a log cleanup tool? It needs to delete old log files from our servers so disks don't fill up."*

If you feed this prompt directly to an AI coding agent, it will generate arbitrary code that might delete the wrong files, lack safety dry-runs, hardcode file paths, or crash on permission errors.

---

## Exercise Instructions

1. Open a new conversation with Antigravity.
2. Activate the problem framer skill by prompting:
   ```text
   @problem-framer
   Here is a request from my lead:
   "Hey, can you quickly whip up a log cleanup tool? It needs to delete old log files from our servers so disks don't fill up."
   Help me frame this into a clear problem specification before we write any code.
   ```
3. Answer the coach's Socratic questions. Consider:
   - What directory should it scan?
   - How do we define "old"? (Days? Hours? File modification time vs creation time?)
   - File patterns: should it only target `.log` or `.gz` files?
   - Crucial safety feature: Should there be a `--dry-run` flag so users can see what would be deleted without actually deleting?
   - What is explicitly out of scope? (e.g., remote SSH deletion, automated cron daemon mode).
4. Review the generated `problem_spec.md`. Once satisfied, approve it!
