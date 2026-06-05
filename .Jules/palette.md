## 2026-06-05 - Robust Push-to-Talk Interactions
**Learning:** Implementing Push-to-Talk (PTT) requires window-level 'pointerup' listeners to ensure recording stops even if the user moves the pointer outside the button. Additionally, the Space bar is the expected keyboard shortcut for PTT, and providing a visual <kbd> hint improves discoverability.
**Action:** Use 'onpointerdown' on the button with 'e.preventDefault()' to start, and 'window.onpointerup' to stop. Always pair with Space bar support and 'aria-pressed' attributes.
