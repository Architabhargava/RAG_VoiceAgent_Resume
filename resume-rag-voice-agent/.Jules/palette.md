## 2025-05-10 - Robust Voice Interaction Patterns
**Learning:** For Push-to-Talk interfaces, using button-specific 'onmouseup' is unreliable if the user drags off the element. Additionally, asynchronous microphone initialization can lead to 'hot mic' race conditions if the user releases the button before the stream is ready.
**Action:** Always use window-level 'pointerup' to terminate interactions reliably. Implement a 'recording intent' flag that is checked immediately after 'getUserMedia' resolves to ensure the microphone is only activated if the user is still holding the trigger.

## 2025-05-10 - Vanilla CSS Focus States
**Learning:** In projects without Tailwind or similar utility frameworks, properties like 'ring' are not available.
**Action:** Use multi-layered 'box-shadow' on ':focus-visible' (e.g., 'box-shadow: 0 0 0 2px white, 0 0 0 4px color') to create a high-contrast, accessible focus ring that works in all modern browsers.
