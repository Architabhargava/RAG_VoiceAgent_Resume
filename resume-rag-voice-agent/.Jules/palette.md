## 2025-05-15 - Operator Precedence in Keyboard Event Listeners
**Learning:** When implementing global keyboard shortcuts (like Space bar for Push-to-Talk), complex conditional logic in event listeners requires careful parenthesizing to ensure correct operator precedence (e.g., `&&` before `||`). Specifically, when checking for a key AND (target A OR target B), the OR conditions MUST be wrapped in parentheses.
**Action:** Always wrap target-specific or alternative key conditions in parentheses when combined with universal constraints (like `e.code` or `e.repeat`) in keyboard event handlers.

## 2025-05-15 - Robust Interaction with Pointer Events
**Learning:** For "Push-to-Talk" or "Press-and-Hold" interfaces, using `onpointerdown` on the target element combined with a window-level `pointerup` listener provides a more reliable experience across devices (mouse, touch, stylus) and ensures states are cleaned up even if the interaction ends outside the original element.
**Action:** Prefer `pointer` events over `mouse` or `touch` events for press-and-hold interactions, and always use a global `pointerup`/`pointercancel` to reset interaction states.
