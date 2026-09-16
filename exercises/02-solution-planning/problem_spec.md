# Problem Specification: In-Memory Event Bus with Retry & DLQ

**Status**: Approved  

---

## 1. Problem Statement
Build an in-memory Publish/Subscribe Event Bus that allows decoupling components. Subscribers register callbacks for specific topic strings. When an event is published to a topic, all registered callbacks are executed. If a subscriber callback raises an exception, the event bus retries up to `max_retries` times; if it still fails, the failed event and error are pushed to a Dead-Letter Queue (DLQ).

---

## 2. In Scope vs Out of Scope
### In Scope
- Registering multiple handlers per topic.
- Publishing events (payload dict/object) to matching topics.
- Retry execution with configurable `max_retries` (default: 3).
- Dead-letter queue array containing `{"event": ..., "error": ..., "attempts": ...}`.
- Single-process / in-memory only.

### Out of Scope (Non-Goals)
- Network persistence, Redis/Kafka backends, or disk persistence.
- Async thread pools or process multiprocessing (synchronous dispatch is sufficient).
- Wildcard topic pattern matching (e.g. `user.*`).

---

## 3. Acceptance Criteria
- [ ] **AC-1**: Publishing to a topic with 2 registered handlers calls both handlers with the event payload.
- [ ] **AC-2**: Publishing to a topic with no handlers is a silent no-op (no exceptions thrown).
- [ ] **AC-3**: When a handler fails, it is retried up to `max_retries` times.
- [ ] **AC-4**: If a handler fails all retries, the failed event is captured in the DLQ list and other handlers are not blocked.
- [ ] **AC-5**: Handlers can unsubscribe from topics.
