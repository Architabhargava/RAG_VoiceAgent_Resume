## 2025-05-22 - [Push-to-Talk UX & Accessibility]
**Learning:** Use `pointerdown` on elements combined with a window-level `pointerup` listener to ensure interaction states (like voice recording) are reliably terminated even if the pointer is released outside the target element.
**Action:** Always implement global release listeners for "hold-to-activate" patterns.

**Learning:** When implementing global keyboard shortcuts (e.g., Space bar), always verify that the `event.target` is not an input, textarea, or contentEditable element to prevent interference with user text entry.
**Action:** Use a utility check for input focus before triggering global hotkeys.

**Learning:** Explicitly stopping all media stream tracks (`stream.getTracks().forEach(track => track.stop())`) is necessary to ensure the browser's microphone hardware indicator (e.g., red light or icon) turns off immediately after recording stops.
**Action:** Include track cleanup in `MediaRecorder.onstop` or the main stop recording logic.
