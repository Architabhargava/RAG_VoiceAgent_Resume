## 2026-06-23 - Reliable Push-to-Talk Interactions
**Learning:** Attaching the release listener (e.g., 'pointerup') to the 'window' object rather than the button itself ensures the action terminates reliably even if the pointer moves off the element before release. Additionally, 'pointerdown' is preferred over 'mousedown' for unified support across mouse and touch devices.
**Action:** Use window-level 'pointerup' listeners for all "hold-to-activate" UI patterns to prevent stuck states and ensure a consistent user experience.
