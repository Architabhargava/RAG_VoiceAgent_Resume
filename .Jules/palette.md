## 2026-07-03 - Reliable Push-to-Talk Interactions

**Learning:** Implementing "hold-to-talk" UX purely on a button element's `mouseup` or `pointerup` is brittle because users often move their pointer off the element before releasing. Additionally, global keyboard shortcuts like the Space bar can interfere with accessibility if they trigger while the user is typing in a text field.

**Action:** Attach release listeners (`pointerup`, `keyup`) to the `window` object to ensure the interaction always terminates correctly. When implementing global keyboard triggers, always verify that the `event.target` is not an input, textarea, or contentEditable element to prevent accidental activation during text entry.
