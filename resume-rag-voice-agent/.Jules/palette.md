## 2026-06-12 - [Enhanced Push-to-Talk Interaction]
**Learning:** Using 'pointerdown' on the trigger element combined with a window-level 'pointerup' listener ensures that recording reliably terminates even if the user moves their pointer away from the button before releasing. Adding 'aria-pressed' and keyboard shortcuts (Space bar) significantly improves accessibility and user intuition for voice-based interfaces.
**Action:** Always prefer 'pointer' events over 'mouse' events for cross-device compatibility, and provide visual/keyboard hints like <kbd> tags for hidden shortcuts.
