## 2025-05-14 - Robust Push-to-Talk Interactions
**Learning:** Reliable push-to-talk (PTT) requires handling "release" events globally (`window.onpointerup`) rather than just on the button, and should also listen for `pointercancel` to handle interruptions like system dialogs or scrolling.
**Action:** Always attach release listeners to the window and include `pointercancel` when implementing PTT or drag-and-drop.
