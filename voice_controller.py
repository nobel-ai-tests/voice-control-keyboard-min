import speech_recognition as sr
from pynput.keyboard import Key, Controller
import sys
import time

# Initialize keyboard controller
keyboard = Controller()

def simulate_key(key):
    keyboard.press(key)
    keyboard.release(key)
    print(f"Executed: {key}")

def simulate_typing(text):
    keyboard.type(text)
    print(f"Typed: {text}")

def handle_command(text):
    if text == "quit":
        print("Exiting...")
        return False
    elif text == "enter":
        simulate_key(Key.enter)
    elif text == "ok":
        simulate_typing("ok")
        simulate_key(Key.enter)
    elif text == "clear all":
        print("Clearing for 5 seconds...")
        end_time = time.time() + 5
        while time.time() < end_time:
            simulate_key(Key.backspace)
            time.sleep(0.05)
        print("Executed: 5s Backspace Clear")
    elif text == "stop":
        simulate_key(Key.esc)
    else:
        simulate_typing(text)
    return True

def voice_controller():
    r = sr.Recognizer()
    mic = sr.Microphone()

    print("Voice Controller Started.")
    print("Commands:")
    print("  'enter' / 'ok' -> Presses Enter key")
    print("  'clear all'    -> Clears all text (Ctrl+A + Backspace)")
    print("  'stop'         -> Presses Esc key")
    print("  'quit'         -> Exits this script")
    print("  Any other speech will be typed as text.")
    print("-" * 30)

    try:
        with mic as source:
            print("Adjusting for ambient noise... (1 second)")
            r.adjust_for_ambient_noise(source, duration=1)
            
            while True:
                print("\nListening...")
                try:
                    audio = r.listen(source, timeout=None, phrase_time_limit=5)
                    print("Processing...")
                    
                    text = r.recognize_google(audio).lower().strip()
                    print(f"Recognized: '{text}'")

                    if not handle_command(text):
                        break
                        
                except sr.UnknownValueError:
                    # Silently ignore if no speech is recognized
                    pass
                except sr.RequestError as e:
                    print(f"Error: Could not request results; {e}")
                except Exception as e:
                    print(f"Unexpected error: {e}")

    except KeyboardInterrupt:
        print("\nStopped by user.")
    except OSError as e:
        print(f"\nOS Error: {e}")
        print("Tip: If you are in WSL, ensure your microphone is connected via usbipd or PulseAudio.")
    except Exception as e:
        print(f"\nInitialization error: {e}")

if __name__ == "__main__":
    voice_controller()
