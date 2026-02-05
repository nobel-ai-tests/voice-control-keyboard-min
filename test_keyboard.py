from pynput.keyboard import Key, Controller
import time

def test_keyboard():
    keyboard = Controller()
    
    print("Wait 3 seconds... Switch to a text editor!")
    time.sleep(3)
    
    print("Typing 'Hello World'...")
    keyboard.type("Hello World")
    
    print("Pressing Enter...")
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)
    
    print("Pressing Esc...")
    keyboard.press(Key.esc)
    keyboard.release(Key.esc)
    
    print("Done.")

if __name__ == "__main__":
    test_keyboard()
