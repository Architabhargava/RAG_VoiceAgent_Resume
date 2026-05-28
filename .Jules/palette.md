## 2025-05-28 - Reliable Push-to-Talk Pattern
**Learning:** For Push-to-Talk interfaces, using `pointerdown` on the trigger element combined with a `window` level `pointerup` listener ensures the recording is reliably terminated even if the pointer is moved outside the button before release.
**Action:** Always use window-level release listeners for "hold-to-activate" interactions to prevent "stuck" active states.

## 2025-05-28 - Dynamic Status Accessibility
**Learning:** Status messages in voice interfaces (like "Recording...", "Processing...") are often missed by screen readers if they aren't marked as ARIA live regions.
**Action:** Use `aria-live="polite"` on status containers to ensure state transitions are announced to assistive technology users.
