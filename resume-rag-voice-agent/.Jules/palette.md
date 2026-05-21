## 2026-05-21 - [Push-to-Talk Accessibility and Interaction Robustness]
**Learning:** Using `pointerdown` on the button and a window-level `pointerup` listener provides a much more reliable "Push-to-Talk" experience, especially on mobile or when the user's pointer accidentally leaves the button area. Combining this with an `isRecordingIntent` flag handles asynchronous microphone permission races gracefully.
**Action:** Always prefer window-level release listeners for "hold-to-activate" interactions and use intent flags to manage async state transitions.

**Learning:** Global keyboard shortcuts (like Space for recording) must be carefully constrained to avoid interfering with text entry fields (INPUT, TEXTAREA, contentEditable) and should handle `event.repeat` to prevent rapid trigger cycles.
**Action:** Implement a standard check `if (target.tagName !== 'INPUT' && ...)` and `if (e.repeat) return` for all global hotkeys.
