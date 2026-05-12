## 2025-05-15 - Dynamic ARIA labels for stateful buttons
**Learning:** When a button's text content changes dynamically (e.g., 'Push to Talk' -> 'Release to Send'), the `aria-label` should be updated simultaneously to ensure screen readers provide accurate context to users in real-time.
**Action:** Always synchronize `aria-label` updates with `textContent` changes in interactive elements.

## 2025-05-15 - Robust local WebSocket discovery
**Learning:** Using `window.location.host` for WebSockets can fail in multi-port local dev environments (e.g., frontend on 5173, backend on 8000).
**Action:** Implement a fallback check for `localhost` or empty hostnames to hardcode the known backend development port.
