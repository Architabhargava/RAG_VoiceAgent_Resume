## 2026-05-08 - Enhanced Push-to-Talk Pattern
**Learning:** For voice-based interfaces, providing immediate visual (pulse animation) and auditory/screen-reader (aria-live) feedback significantly reduces user anxiety during asynchronous microphone initialization. Keyboard support via Space bar is essential for parity with professional PTT tools.
**Action:** Always implement pointerdown/pointerup for robust mobile/desktop touch support and include a global keyboard listener with input-check exclusions for the Space bar.
