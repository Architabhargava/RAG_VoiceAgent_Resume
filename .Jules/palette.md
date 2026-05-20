# Palette's Journal - Resume RAG Voice Agent

## 2025-05-14 - Initializing Journal
**Learning:** Establishing a journal to track UX and accessibility improvements helps maintain a consistent vision across tasks.
**Action:** Always check this journal at the start of a session.

## 2025-05-14 - Robust Push-to-Talk Patterns
**Learning:** Using `pointerdown` on a button combined with a `window.addEventListener("pointerup", ...)` ensures recording states are reliably cleaned up even if the interaction ends outside the button's boundaries.
**Action:** Prefer window-level cleanup for PTT or drag interactions.

## 2025-05-14 - Voice UI Accessibility
**Learning:** Adding `aria-live="polite"` to status indicators in voice apps ensures screen readers announce dynamic updates (like "Recording..." or "Playing response...") without disrupting the primary flow.
**Action:** Use `aria-live` for all asynchronous status updates.
