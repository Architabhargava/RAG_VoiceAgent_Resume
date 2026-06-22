## 2024-05-22 - [Push-to-Talk Interaction Pattern]
**Learning:** For voice-based interfaces, a "Push-to-Talk" (PTT) model using both mouse and keyboard triggers significantly improves the user's sense of control and prevents accidental noise transmission. Attaching the release listener to the `window` object ensures the recording stops even if the user's pointer moves off the button.

**Action:** Always implement PTT with `pointerdown`/`pointerup` (on window) and Spacebar (`keydown`/`keyup`) listeners. Ensure `aria-pressed` and `aria-live` are used to communicate state to screen readers, and provide a visual pulse during active recording.
