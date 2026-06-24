## 2025-05-14 - [Robust Push-to-Talk Implementation]
**Learning:** For a voice interaction UI, using `pointerdown/up` instead of `mousedown/up` is critical for cross-device compatibility, but it must be paired with a window-level `pointerup` listener to ensure recording stops even if the user's cursor leaves the button area. Additionally, state synchronization between multi-modal triggers (Space bar and Pointer) prevents conflicting start/stop calls.
**Action:** Always implement PTT with a state tracker (`isRecording`, `activeSource`) and global release listeners. Ensure all media tracks are explicitly stopped (`track.stop()`) on completion to clear system microphone indicators immediately.
>>>>>>> REPLACE
