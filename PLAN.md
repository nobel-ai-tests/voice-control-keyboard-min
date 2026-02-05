# Plan: Voice Controller for Gemini CLI

## Goal
Create a Python script that captures voice input, converts it to text, and simulates keyboard events to control the Gemini CLI. Specific voice commands will map to specific key presses (Enter, Esc), while general speech will be typed as text.

## Requirements
*   **OS:** Linux
*   **Language:** Python
*   **Key Libraries:**
    *   `SpeechRecognition`: For converting speech to text.
    *   `pyaudio`: For accessing the microphone.
    *   `pynput` (or `pyautogui`): For simulating keyboard input.

## Steps

### 1. Environment Setup
*   Create a Python virtual environment.
*   Install system dependencies for audio (e.g., `portaudio19-dev` for `pyaudio` on Linux).
*   Install Python packages: `SpeechRecognition`, `pyaudio`, `pynput`.

### 2. Verify Audio Input & Recognition
*   Create a script `test_audio.py` to:
    *   List available microphones.
    *   Record a short sample.
    *   Use `SpeechRecognition` (defaulting to Google Web Speech API for simplicity) to transcribe the audio.
    *   Print the recognized text to stdout to verify accuracy.

### 3. Verify Keyboard Simulation
*   Create a script `test_keyboard.py` to:
    *   Wait for a few seconds (to allow switching focus).
    *   Simulate typing text (e.g., "Hello World").
    *   Simulate pressing specific keys (Enter, Esc).

### 4. Implementation: The Voice Controller
*   Create `voice_controller.py`.
*   **Logic Loop:**
    1.  Continuously listen to the microphone.
    2.  On speech detection, transcribe to text (lowercase for comparison).
    3.  **Command Parsing:**
        *   If text == "enter" or "ok": Press `Enter` key.
        *   If text == "clear all": Simulate `Ctrl+A` then `Backspace`.
        *   If text == "stop": Press `Esc` key.
        *   If text == "quit": Exit script.
        *   *Else*: Type the recognized text as-is.
*   Include a mechanism to exit the controller script itself (e.g., a specific "shutdown" voice command or KeyboardInterrupt).

### 5. Integration Test
*   Run the `voice_controller.py` script.
*   Open a new terminal window with Gemini CLI running.
*   Focus the Gemini CLI window.
*   Test commands:
    *   Say "yes" -> Verify "yes" appears.
    *   Say "enter" -> Verify action is confirmed.
    *   Say "stop" -> Verify action is cancelled/stopped.
    *   Say random prompt -> Verify text is entered.

## Potential Issues & Mitigations
*   **Noise:** `SpeechRecognition` has `adjust_for_ambient_noise`.
*   **Latency:** Cloud-based recognition might have a delay. We will accept this for the MVP or switch to an offline engine like `vosk` if needed.
*   **Permissions:** Ensure the terminal/script has permission to capture input and simulate keys (Wayland on Linux might be restrictive; X11 is assumed or `uinput` might be needed, but `pynput` is the standard first try).
