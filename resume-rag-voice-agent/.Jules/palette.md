## 2026-05-27 - [PTT Interaction Robustness]
**Learning:** For Push-to-Talk interfaces, using 'pointerdown' and window-level 'pointerup' provides the most reliable experience across mouse and touch. Coupling this with an 'isRecordingIntent' flag solves 'hot mic' race conditions during asynchronous microphone initialization.
**Action:** Always use 'isRecordingIntent' to track user engagement during async setup and synchronize ARIA states with visual changes.
