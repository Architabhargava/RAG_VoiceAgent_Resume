## 2025-05-14 - Robust Push-to-Talk Interaction
**Learning:** For Push-to-Talk (PTT) interfaces, using `pointerdown` on the trigger element combined with a window-level `pointerup` listener ensures the recording state is reliably terminated even if the interaction ends outside the button's boundaries or across different device types. Adding an immediate "Processing..." status update upon release bridges the gap during asynchronous audio processing.
**Action:** Always use window-level release listeners and immediate visual feedback for PTT to prevent "hot mic" scenarios and UI staleness.
