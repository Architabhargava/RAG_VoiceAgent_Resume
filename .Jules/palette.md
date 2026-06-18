## 2026-06-18 - [Reliable Push-to-Talk Pattern]
**Learning:** For 'hold-to-talk' interactions, attaching the release listener (pointerup/keyup) to the 'window' instead of the button ensures the action terminates correctly even if the user's pointer moves off the button or the focus shifts.
**Action:** Always use global release listeners for continuous-hold UI elements to prevent state desync.
