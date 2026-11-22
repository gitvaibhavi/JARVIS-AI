import pyaudio
import wave

devices = [1, 5, 9, 18, 19, 20]

p = pyaudio.PyAudio()

for device in devices:

    try:

        info = p.get_device_info_by_index(device)

        print(f"\nTesting Device {device}: {info['name']}")

        stream = p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=int(info["defaultSampleRate"]),
            input=True,
            input_device_index=device,
            frames_per_buffer=1024
        )

        frames = []

        print("Speak for 5 seconds...")

        for i in range(int(info["defaultSampleRate"] / 1024 * 5)):
            frames.append(stream.read(1024, exception_on_overflow=False))

        stream.stop_stream()
        stream.close()

        wf = wave.open(f"mic_{device}.wav", "wb")
        wf.setnchannels(1)
        wf.setsampwidth(p.get_sample_size(pyaudio.paInt16))
        wf.setframerate(int(info["defaultSampleRate"]))
        wf.writeframes(b"".join(frames))
        wf.close()

        print("Saved")

    except Exception as e:
        print(e)

p.terminate()