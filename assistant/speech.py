import pyttsx3
import re


class JarvisSpeech:

    def __init__(self):
        self.rate = 170
        self.volume = 1.0

    def clean_text(self, text):

        text = str(text)

        text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
        text = re.sub(r"\*(.*?)\*", r"\1", text)
        text = re.sub(r"`(.*?)`", r"\1", text)

        text = re.sub(r"#", "", text)
        text = re.sub(r"[-•]", "", text)

        text = re.sub(
            r"[^a-zA-Z0-9.,!?'\s]",
            "",
            text
        )

        text = text.replace("\n", " ")

        return " ".join(text.split())

    def speak(self, text):

        clean = self.clean_text(text)

        if not clean:
            return

        engine = pyttsx3.init("sapi5")
        #engine = pyttsx3.init()

        engine.setProperty("rate", self.rate)
        engine.setProperty("volume", self.volume)

        voices = engine.getProperty("voices")

        if len(voices) > 1:
            engine.setProperty("voice", voices[1].id)

        print("Jarvis Speaking...")

        engine.say(clean)
        engine.runAndWait()
        engine.stop()

        print("Finished Speaking...")