# Palette's Journal 🎨

This journal tracks critical UX and accessibility learnings discovered during development.

## 2026-07-04 - Robust Push-to-Talk Interactions

**Learning:** Pointer events provide a more unified way to handle both mouse and touch interactions than traditional mouse events. Additionally, attaching the release listener to the `window` object ensures the action (like stopping a recording) always completes even if the user moves their pointer outside the target element before releasing.

**Action:** Prefer `pointerdown`/`pointerup` over `mousedown`/`mouseup`, and always bind the "up" or "release" event to the `window` for interaction patterns that require a specific state to be maintained while the button is held.

## 2026-07-04 - Keyboard Shortcut Discoverability

**Learning:** Users often don't know keyboard shortcuts exist unless they are explicitly shown. Using the `<kbd>` element provides a standard, semantically correct way to show these shortcuts without cluttering the UI.

**Action:** Use `<kbd>` to highlight keyboard shortcuts near the primary interaction element to improve discoverability for power users while maintaining accessibility for others.
