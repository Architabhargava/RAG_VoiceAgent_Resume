## 2025-05-15 - [Multi-modal Push-to-Talk Interactions]
**Learning:** When supporting both keyboard (Space) and pointer events for a push-to-talk interface, simply using boolean flags is insufficient. A release event from one source (e.g., lifting the Space bar) could prematurely terminate an action initiated by another (e.g., holding the button with a mouse).
**Action:** Track an `activeSource` (e.g., 'keyboard' or 'pointer') when starting the action and only permit the corresponding 'up' event to terminate it.

## 2025-05-15 - [Immediate Microphone Hardware Release]
**Learning:** Calling `mediaRecorder.stop()` only stops the recording process but may leave the media stream active, causing the browser's microphone indicator (e.g., the red dot or hardware LED) to remain on, which can lead to user privacy concerns.
**Action:** Explicitly iterate through and stop all tracks in the media stream (`stream.getTracks().forEach(track => track.stop())`) within the recorder's stop logic to ensure immediate hardware release.
