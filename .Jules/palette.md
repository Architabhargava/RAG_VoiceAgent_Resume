## 2026-06-11 - [Enhanced Multi-modal Voice Interaction]
**Learning:** When supporting both keyboard (Space) and pointer (Click) triggers for a push-to-talk action, using a single interaction state can lead to "ghost" releases if one input is used while the other is active. Additionally, users expect immediate hardware feedback; failing to stop media tracks keeps the microphone active in the browser UI, causing confusion.
**Action:** Implement an `activeSource` variable to track which input (keyboard vs. pointer) initiated the action, and ensure all media tracks are explicitly stopped in the `onstop` handler to provide a clean state and clear hardware indicators.

## 2026-06-11 - [Accessibility in Voice Agents]
**Learning:** For voice-driven applications, visual status updates (like "Recording..." or "Processing...") are often missed by screen readers if not specifically marked. Icon-only states or color-only changes are insufficient for accessibility.
**Action:** Always use `aria-live="polite"` on status containers and synchronize `aria-label` and `aria-pressed` on the primary interaction button to ensure state changes are announced and programmatically accessible.
