# Gemini Voice Controller

A specialized Python utility designed to provide voice-command capabilities for the Gemini CLI and other terminal-based applications. It transcribes real-time speech into keyboard events, allowing for hands-free interaction.

## File Structure

```text
.
├── ACT.md               # Activity log
├── GEMINI.md            # Original project documentation
├── PLAN.md              # Project planning
├── TODO.md              # Task list
├── TEST.md              # Testing documentation
├── requirements.txt      # Python dependencies
├── voice_controller.py   # Main entry point for the voice controller
├── test_audio.py        # Audio capture tests
├── test_keyboard.py     # Keyboard simulation tests
├── test_voice_logic.py  # Voice command logic tests
├── .gitignore           # Git ignore patterns
└── venv/                # Python virtual environment (ignored by git)
```

## Installation

### 1. System Dependencies (Linux/WSL)
The script requires PortAudio for microphone access and Xlib for keyboard simulation on Linux. Install them via your package manager:

```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio libx11-dev
```

### 2. Setup Virtual Environment
It is recommended to use the provided virtual environment to ensure dependency isolation:

```bash
# Create the environment if not present
python3 -m venv venv

# Activate the environment
source venv/bin/activate
```

### 3. Install Python Packages
Install the necessary Python libraries using `pip`:

```bash
pip install -r requirements.txt
```

## Usage

1.  **Start the Controller**:
    ```bash
    python3 voice_controller.py
    ```
2.  **Focus the Target Terminal**: Switch focus to the terminal window where you want the transcribed text to appear (e.g., Gemini CLI).
3.  **Voice Commands**:
    - **Transcription**: Simply speak, and your words will be typed into the terminal.
    - **`enter`**: Submits the current line.
    - **`ok`**: Types "ok" and presses Enter.
    - **`clear all`**: Deletes the current input by holding Backspace.
    - **`stop`**: Presses the Escape key.
    - **`quit`**: Stops the voice controller.

## Technical Specifications

- **Language**: Python 3.12+
- **Speech Recognition**: `SpeechRecognition` library using Google Web Speech API.
- **Keyboard Simulation**: `pynput` for cross-platform keyboard control.
- **Audio Capture**: `PyAudio`.

## Troubleshooting

- **WSL Microphone Access**: If running in WSL, use `usbipd` to pass through your USB microphone.
- **Input Permissions**: On Linux, ensure the terminal has permissions to simulate input (standard on X11; Wayland might require extra steps).
- **Ambient Noise**: The script adjusts for ambient noise on startup; a quiet environment improves accuracy.

## Development & Testing

Run the logic tests to verify command mappings without a microphone:

```bash
python3 test_voice_logic.py
```
