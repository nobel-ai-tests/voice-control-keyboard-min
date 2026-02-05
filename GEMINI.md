# Gemini Voice Controller

A specialized Python utility designed to provide voice-command capabilities for the Gemini CLI and other terminal-based applications. It transcribes real-time speech into keyboard events, allowing for hands-free interaction.

## Technical Specifications

### Core Technologies
- **Language**: Python 3.12+
- **Speech Recognition**: `SpeechRecognition` library using the Google Web Speech API (Online).
- **Keyboard Simulation**: `pynput` for cross-platform keyboard control.
- **Audio Capture**: `PyAudio` (interface to PortAudio).

### Command Mapping Logic
The controller operates in a continuous loop, parsing recognized speech into specific actions:

| Voice Command | Key Combination | Action |
| :--- | :--- | :--- |
| `enter` | `Key.enter` | Submits the current line or command. |
| `ok` | `ok` + `Enter` | Types "ok" and then submits. |
| `clear all` | `Backspace` (Repeated) | Presses Backspace for 5 seconds to clear text. |
| `stop` | `Key.esc` | Cancels current operation or exits menu. |
| `quit` | N/A | Gracefully shuts down the voice controller script. |
| *Any other speech* | `keyboard.type(text)` | Transcribes the spoken words directly as text. |

## Setup Instructions

### 1. System Dependencies (Linux/WSL)
The script requires PortAudio for microphone access. Install it via your package manager:

```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio
```

### 2. Virtual Environment Configuration
It is recommended to use the provided virtual environment to ensure dependency isolation:

```bash
# Create the environment if not present
python3 -m venv venv

# Activate the environment
source venv/bin/activate
```

### 3. Python Package Installation
Install the necessary Python libraries:

```bash
pip install SpeechRecognition pyaudio pynput
```

## Usage

1.  **Start the Controller**:
    ```bash
    ./venv/bin/python3 voice_controller.py
    ```
2.  **Focus Gemini CLI**: Switch focus to the terminal window where Gemini CLI is running.
3.  **Speak**:
    - Say "How is the weather today?" to type the prompt.
    - Say "ok" to send it.
    - Say "clear all" if you make a mistake.

## Troubleshooting

- **WSL Microphone Access**: If running in WSL, you may need to use `usbipd` to pass through your USB microphone or configure a PulseAudio server on Windows.
- **Input Permissions**: On some Linux distributions, the terminal might require permissions to simulate input (X11 is generally supported out of the box; Wayland may require specific configuration).
- **Ambient Noise**: The script automatically adjusts for noise on startup, but a quiet environment is recommended for high accuracy.

## Development & Testing
- **Logic Tests**: Run `python3 test_voice_logic.py` to verify command mappings without requiring a microphone.
- **Mocking**: The project uses `unittest.mock` to simulate speech and keyboard events for CI/CD compatibility.
