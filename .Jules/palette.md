## 2025-05-11 - Robust Push-to-Talk Interactions
**Learning:** For voice interfaces, combining `aria-live="polite"` on status messages with `aria-pressed` on the recording button significantly improves accessibility. Using Pointer Events with a window-level listener ensures that recording states are reliably cleaned up even if the user releases their click/touch outside the button boundaries.
**Action:** Always use window-level 'pointerup' and 'keyup' listeners for state-heavy interactions like Push-to-Talk to ensure UI synchronization and hardware (microphone) release.
