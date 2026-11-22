import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone(device_index=5, sample_rate=44100) as source:
    print("Recording for 20 seconds...")
    audio = r.record(source, duration=20)

with open("recorded.wav", "wb") as f:
    f.write(audio.get_wav_data())

print("Done.")