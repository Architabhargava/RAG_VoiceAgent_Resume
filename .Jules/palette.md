# Palette's Journal - Resume Voice Agent

## 2025-05-14 - Enhancing Voice Interaction UX
**Learning:** Push-to-talk (PTT) interfaces often suffer from race conditions where the user releases the button before `getUserMedia` resolves, leading to unexpected recording states. Additionally, global keyboard shortcuts (like Space) and visual transitions significantly improve the "feel" of voice agents.
**Action:** Always check the active interaction state immediately after `getUserMedia` resolves, and use `aria-pressed` to communicate the PTT state to screen readers.
