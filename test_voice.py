from assistant.speech import JarvisSpeech
import time

jarvis = JarvisSpeech()

while True:
    jarvis.speak("Hello Vaibhavi. This is a speech test.")
    time.sleep(2)