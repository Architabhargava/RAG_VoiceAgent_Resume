## 2025-05-15 - [Push-to-Talk Interaction Robustness]
**Learning:** Naive Push-to-Talk implementations using `mousedown`/`mouseup` are brittle. Using `pointerdown` on the button combined with a global `window` listener for `pointerup` ensures the recording stops even if the user's pointer leaves the button area. Additionally, an `isRecordingIntent` flag is necessary to handle the asynchronous delay of `getUserMedia`, preventing a "hot mic" if the user releases the button before the stream is ready.
**Action:** Always use window-level release listeners and intent flags for PTT interfaces. Explicitly stop all media tracks (`stream.getTracks().forEach(t => t.stop())`) to ensure the microphone hardware indicator turns off immediately.

## 2025-05-15 - [Keyboard Support for PTT]
**Learning:** Adding Space bar support for PTT significantly improves accessibility and UX, but it must be guarded against `event.repeat` (to avoid multiple starts) and checked against the `event.target` to ensure it doesn't trigger while the user is typing in an input or textarea.
**Action:** Implement global `keydown`/`keyup` for PTT with `!event.repeat` and `isInput` checks. Use `<kbd>` elements to visually hint these shortcuts to the user.
