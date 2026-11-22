import speech_recognition as sr

print("Available microphones:\n")

for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"{i}: {name}")

print("\nTesting microphones...\n")

for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print("=" * 60)
    print(f"Testing {i}: {name}")

    try:
        r = sr.Recognizer()

        with sr.Microphone(device_index=i) as source:
            r.adjust_for_ambient_noise(source, duration=1)
            print("Speak 'Hello Jarvis'...")
            audio = r.listen(source, timeout=5, phrase_time_limit=3)

        text = r.recognize_google(audio)
        print("SUCCESS:", text)

    except Exception as e:
        print("FAILED:", e)