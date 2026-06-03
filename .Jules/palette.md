## 2025-06-03 - [Reliable Push-to-Talk Interactions]
**Learning:** For voice interfaces, using `pointerdown` on the button combined with a window-level `pointerup` listener ensures that recording reliably stops even if the user moves their finger or mouse off the button before releasing. Synchronizing `aria-pressed`, `aria-label`, and visual classes (like a pulse animation) provides a cohesive experience for both sighted and screen-reader users.
**Action:** Always implement Push-to-Talk or "hold-to-interact" patterns using window-level release listeners and comprehensive ARIA state management.

## 2025-06-03 - [Keyboard Shortcuts for Voice]
**Learning:** The Space bar is a standard expectation for voice agents. Using `event.repeat` prevents rapid re-triggering of the recording logic, and checking `event.target` avoids interfering with text inputs. Visual hints using the `<kbd>` element significantly improve discoverability of these "invisible" shortcuts.
**Action:** Provide keyboard shortcuts (like Space) for primary voice actions, protected by repeat and target checks, and explicitly label them in the UI with styled `<kbd>` tags.
