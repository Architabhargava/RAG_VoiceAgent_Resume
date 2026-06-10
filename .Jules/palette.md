## 2026-06-10 - [Robust Push-to-Talk Interaction]
**Learning:** For voice interfaces, a robust Push-to-Talk mechanism requires multi-modal input (Pointer + Keyboard) and global release listeners to ensure the microphone isn't left active if the user drags their pointer off the button or switches focus. Using the `<kbd>` element with explicit CSS styling significantly improves the discoverability of keyboard shortcuts.
**Action:** Implement global 'pointerup' listeners and 'Space' key handlers (with 'event.repeat' checks) for any hold-to-interact UI elements.
