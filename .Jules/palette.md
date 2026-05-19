## 2024-05-19 - Preventing "Hot Mic" Race Conditions
**Learning:** In Push-to-Talk interfaces, a race condition can occur if the user releases the button before `getUserMedia` resolves. If not handled, the microphone may stay active even though the user intended to stop recording.
**Action:** Use a persistent `isRecordingIntent` flag and verify it immediately after the `getUserMedia` promise resolves. If the intent was lost, explicitly stop all media stream tracks to ensure the microphone is deactivated.
