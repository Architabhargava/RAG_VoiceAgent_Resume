## 2026-06-09 - [Multi-modal Input Safety]
**Learning:** When supporting multi-modal triggers (e.g., Space bar and Pointer events) for a push-to-talk action, tracking the active input source is essential to prevent a release event from one source incorrectly terminating an action started by another.
**Action:** Use an `activeSource` variable to lock the recording state to the initiating input (keyboard or pointer) until that specific input is released.
