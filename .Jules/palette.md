## 2025-05-15 - [Safe Media Track Management]
**Learning:** In push-to-talk voice interfaces, `MediaRecorder.stop()` alone does not always turn off the microphone hardware indicator immediately. Additionally, asynchronous `getUserMedia` calls can create race conditions if the user releases the trigger before the promise resolves.
**Action:** Always iterate through `stream.getTracks()` and call `track.stop()` in the `onstop` handler. Implement a state flag (`isActive`) and check it immediately after `await getUserMedia` to safely abort initialization if the interaction has already ended.
