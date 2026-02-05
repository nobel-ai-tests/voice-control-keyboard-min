import speech_recognition as sr

def test_audio():
    # Initialize recognizer
    r = sr.Recognizer()
    
    print("Available Microphones:")
    for index, name in enumerate(sr.Microphone.list_microphone_names()):
        print(f"Microphone with index {index}: {name}")

    print("\nAttempting to listen (5 seconds)... Speak now!")
    
    with sr.Microphone() as source:
        # Adjust for ambient noise
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source, timeout=5)

    print("Transcribing...")
    try:
        text = r.recognize_google(audio)
        print(f"You said: {text}")
    except sr.UnknownValueError:
        print("Google Web Speech could not understand audio")
    except sr.RequestError as e:
        print(f"Could not request results from Google Web Speech service; {e}")

if __name__ == "__main__":
    test_audio()

