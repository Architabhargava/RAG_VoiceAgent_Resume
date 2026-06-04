## 2026-06-04 - [Accessibility & Interaction Robustness for Voice Agents]
**Learning:** For "Push-to-Talk" interfaces, using global `pointerup` and `keyup` listeners is crucial to ensure recording state is reliably terminated, especially if the user moves their pointer off the button or if the application experiences async lag during `getUserMedia`.
**Action:** Always implement a global 'up' strategy (window-level event listeners) and a dedicated 'intent' flag to synchronize UI states with asynchronous hardware initialization like microphone access.
