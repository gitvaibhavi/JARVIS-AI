import os
import queue
import tempfile
import re

import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel


class JarvisListener:

    def __init__(self):

        self.model = WhisperModel(
            "small",
            device="cpu",
            compute_type="int8"
        )

        self.sample_rate = 16000
        
        self.duration = 5

        self.block_size = 1024

        self.silence_threshold = 350

        self.max_record_time = 15      # Maximum recording time

        self.silence_time = 2         # Stop after 2 sec silence

    def listen(self):

        try:

            print("\nListening...")

            audio_queue = queue.Queue()

            recording = []

            silent_blocks = 0

            max_silent_blocks = int(
                self.silence_time *
                self.sample_rate /
                self.block_size
            )

            def callback(indata, frames, time, status):

                audio_queue.put(indata.copy())

            with sd.InputStream(
                device=1,
                samplerate=self.sample_rate,
                channels=1,
                dtype="int16",
                blocksize=self.block_size,
                callback=callback
            ):

                total_blocks = int(
                    self.max_record_time *
                    self.sample_rate /
                    self.block_size
                )

                started = False

                for _ in range(total_blocks):

                    block = audio_queue.get()

                    volume = np.abs(block).mean()

                    if volume > self.silence_threshold:
                        started = True
                        silent_blocks = 0

                    elif started:
                        silent_blocks += 1

                    if started:
                        recording.append(block)

                    if started and silent_blocks >= max_silent_blocks:
                        break

            if len(recording) == 0:
                return ""

            audio = np.concatenate(recording, axis=0)
            
            audio = audio.flatten()
            
            # audio = np.where(
            #     np.abs(audio) < 500,
            #     0,
            #     audio
            # )
            
            audio = audio.astype(np.int16)

            with tempfile.NamedTemporaryFile(
                suffix=".wav",
                delete=False
            ) as f:

                filename = f.name

            write(filename, self.sample_rate, audio)

            print("Recognizing...")

            segments, _ = self.model.transcribe(
                filename,
                beam_size=3,
                language="en",
                vad_filter=True,
                vad_parameters=dict(
                    min_silence_duration_ms=400
                ),
                temperature=0,
                condition_on_previous_text=False,
                compression_ratio_threshold=2.2,
                log_prob_threshold=-1.0,
                no_speech_threshold=0.45
            )

            os.remove(filename)

            text = " ".join(segment.text for segment in segments)

            text = text.strip().lower()
            
            # Remove punctuation at the beginning/end
            text = re.sub(r"[^\w\s]", "", text)
            
            # Remove extra spaces
            text = " ".join(text.split())

            print("You:", text)

            return text

        except Exception as e:

            print("Error:", e)

            return ""