## 2026-06-14 - [Robust Push-to-Talk Interactions]
**Learning:** For "Push-to-Talk" interfaces, using `element.onpointerdown` combined with `window.onpointerup` ensures the recording reliably stops even if the user's pointer leaves the button area. Additionally, explicitly stopping all `MediaStreamTrack` objects in the `onstop` callback is crucial for immediate hardware indicator (mic light) deactivation, providing better user privacy assurance.
**Action:** Always pair local start triggers with global stop listeners for hold-to-act interactions, and ensure full media stream cleanup.
