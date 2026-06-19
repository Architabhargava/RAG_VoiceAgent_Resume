## 2025-05-15 - Robust Push-to-Talk Interaction
**Learning:** Attaching the release listener (e.g., `pointerup`) to the `window` instead of the button ensures that the recording stops reliably even if the user moves their pointer off the button before releasing. Additionally, `touch-action: none` is crucial to prevent mobile browser gestures from interfering with custom touch logic.
**Action:** Always use window-level release listeners for "hold" interactions and apply `touch-action: none` to the interactive element.

## 2025-05-15 - Immediate Microphone Feedback
**Learning:** Explicitly stopping all media stream tracks (e.g., `stream.getTracks().forEach(track => track.stop())`) when recording ends ensures that hardware microphone indicators (like the orange dot on macOS/iOS) turn off immediately, providing better privacy assurance to the user.
**Action:** Manually stop all tracks in the `MediaRecorder.onstop` or similar cleanup handlers.
