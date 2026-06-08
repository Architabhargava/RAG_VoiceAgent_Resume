## 2025-05-14 - Robust Push-to-Talk Interactions
**Learning:** Implementing a reliable Push-to-Talk (PTT) interface requires handling several edge cases beyond simple click events:
1. **Pointer Safety:** Use `pointerdown` on the trigger but a window-level `pointerup` to ensure recording stops even if the pointer leaves the button area.
2. **Async Intent:** Maintain an `isRecordingIntent` flag to handle users releasing the button while a microphone permission prompt is still active.
3. **Keyboard Accessibility:** Map the `Space` bar to the PTT action, ensuring `event.repeat` is handled and focus is on non-input elements.
4. **Visual & ARIA Sync:** Use semantic classes for animations (like a pulse effect) and keep `aria-pressed` and `aria-label` synchronized with the active state.
**Action:** Always use the `isRecordingIntent` pattern combined with global pointer/keyboard listeners for any long-press or hold-to-activate interactions.
