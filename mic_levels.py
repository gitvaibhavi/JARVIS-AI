import pyaudio
import audioop

p = pyaudio.PyAudio()

for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)

    if info["maxInputChannels"] > 0:

        print(f"\nTesting {i}: {info['name']}")

        stream = p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=44100,
            input=True,
            input_device_index=i,
            frames_per_buffer=1024
        )

        for _ in range(20):
            data = stream.read(1024, exception_on_overflow=False)
            volume = audioop.rms(data, 2)
            print(volume)

        stream.stop_stream()
        stream.close()

p.terminate()