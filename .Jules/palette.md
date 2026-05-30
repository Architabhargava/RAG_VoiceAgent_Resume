## 2025-05-14 - [Robust Push-to-Talk Implementation]
**Learning:** For voice interfaces, combining `pointerdown` on the button with a window-level `pointerup` listener ensures recording reliably stops even if the user's pointer leaves the button area. Additionally, using an `isRecordingIntent` flag handles the race condition where a user releases the button before asynchronous microphone permissions are granted.
**Action:** Always use window-level release listeners and intent flags for Push-to-Talk interactions to prevent "stuck" recording states and async race conditions.

## 2025-05-14 - [Keyboard Shortcuts for Voice]
**Learning:** Users expect `Space` bar for Push-to-Talk. Providing a visual hint using the `<kbd>` element improves discoverability, while checking `event.repeat` and `event.target` (to avoid inputs) ensures the shortcut doesn't interfere with typing or trigger multiple times.
**Action:** Include `<kbd>` hints for primary actions and implement keyboard listeners with safety checks for focus and repeat events.
