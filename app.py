from assistant.speech import JarvisSpeech
from assistant.brain import Brain
from automation.apps import AppAutomation
from automation.browser import BrowserAutomation
from assistant.listen import JarvisListener
import re

jarvis = JarvisSpeech()
brain = Brain()
apps = AppAutomation()
browser = BrowserAutomation()
listener = JarvisListener()

print("=" * 50)
print("            JARVIS AI")
print("=" * 50)

jarvis.speak(
    "Hello Your_Name. I am online."
)

while True:

    #command = input("\nYou : ").strip()
    command = listener.listen()
    command = re.sub(r"[^\w\s]", "", command).strip().lower()

    if command == "":
        continue

    command_lower = command.lower()

    # ---------------- EXIT ---------------- #
    # if command_lower in [
    #     "exit", 
    #     "quit", 
    #     "close", 
    #     "shutdown jarvis", 
    #     "jarvis shut down", 
    #     "jarvis shutdown",
    #     "shutdown",
    #     "shut down",
    #     ]:

    #     jarvis.speak("Goodbye Your_Name. Shutting down.")
    #     break
    EXIT_COMMANDS = [
        "exit",
        "quit",
        "close",
        "bye",
        "goodbye",
        "good bye",
        "stop",
        "stop jarvis",
        "shutdown",
        "shut down",
        "shutdown jarvis",
        "shut down jarvis",
        "jarvis shutdown",
        "jarvis shut down",
        "turn off",
        "turn off jarvis",
        "power off",
        "sleep",
        "go to sleep",
        "jarvis sleep",
        "sleep jarvis",
        "rest",
        "take rest",
        "you can rest",
        
        # Indian English
        "bas",
        "बस",
        "enough",
        "that's all",
        "thats all",
        "no thanks",
        "nothing else",
        "ho gaya",
        "hogaya",
        "ho gya",
        "ho gaya jarvis",
        "kaam khatam",
        "work finished",

        # Hindi
        "band ho jao",
        "band ho ja",
        "band hoja",
        "band karo",
        "jarvis band ho jao",
        "jarvis band ho ja",
        "jarvis band karo",
        "so jao",
        "so ja",
        "jarvis so jao",
        "jarvis so ja",
        
        # Gujarati
        "band thai ja",
        "band thai jao",
        "have bas",
        "have puru",
        "jarvis band thai ja",
        "jarvis have bas"
    ]

    if command_lower in EXIT_COMMANDS:
        jarvis.speak("Goodbye Your_Name. Shutting down.")
        break
    
    # ---------------- PERSONAL MEMORY ---------------- #

    if "who am i" in command_lower or "what is my name" in command_lower:

        response = (
            "You are Your_Name. "
            "You are my owner. "
        )

        print("\nJarvis :", response)

        jarvis.speak(response)

        continue

    # Remove punctuation
    command_lower = re.sub(r"[^\w\s]", "", command.lower()).strip()
    
    # # ---------------- OPEN ---------------- #

    # if command_lower.startswith("open "):

    #     item = command[5:].strip()

    #     # First try opening as an application
    #     if apps.open_app(item):
    #         response = f"Opening {item}."

    #     # If not an app, try opening as a website
    #     elif browser.open_website(item):
    #         response = f"Opening {item}."

    #     else:
    #         response = f"I couldn't find {item}."

    #     print("\nJarvis :", response)
    #     jarvis.speak(response)
    #     continue

    # # ---------------- CLOSE ---------------- #

    # if command_lower.startswith("close "):

    #     app = command[6:].strip()

    #     if apps.close_app(app):
    #         response = f"Closing {app}."
    #     else:
    #         response = f"I couldn't close {app}."

    #     print("\nJarvis :", response)
    #     jarvis.speak(response)
    #     continue

    # # ---------------- GOOGLE SEARCH ---------------- #

    # if command_lower.startswith("search "):

    #     query = command[7:].strip()

    #     browser.search_google(query)

    #     response = f"Searching Google for {query}."

    #     print("\nJarvis :", response)
    #     jarvis.speak(response)
    #     continue

    # # ---------------- YOUTUBE ---------------- #

    # if command_lower.startswith("play "):

    #     video = command[5:].strip()

    #     browser.search_youtube(video)

    #     response = f"Playing {video} on YouTube."

    #     print("\nJarvis :", response)
    #     jarvis.speak(response)
    #     continue

    # ---------------- OPEN ---------------- #

    if "open" in command_lower:

        item = (
            command_lower
            .replace("open", "", 1)
            .replace("the ", "")
            .replace("a ", "")
            .replace("an ", "")
            .replace("please ", "")
            .strip()
        )

        print("Opening:", item)

        if apps.open_app(item):
            response = f"Opening {item}."

        elif browser.open_website(item):
            response = f"Opening {item}."

        else:
            response = f"I couldn't find {item}."

        print("\nJarvis :", response)
        jarvis.speak(response)
        continue


    # ---------------- CLOSE ---------------- #

    if "close" in command_lower:

        app = (
            command_lower
            .replace("close", "", 1)
            .replace("the ", "")
            .replace("please ", "")
            .strip()
        )

        print("Closing:", app)

        if apps.close_app(app):
            response = f"Closing {app}."
        else:
            response = f"I couldn't close {app}."

        print("\nJarvis :", response)
        jarvis.speak(response)
        continue


    # ---------------- GOOGLE SEARCH ---------------- #

    if "search" in command_lower:

        query = (
            command_lower
            .replace("search", "", 1)
            .replace("for ", "")
            .strip()
        )

        browser.search_google(query)

        response = f"Searching Google for {query}."

        print("\nJarvis :", response)
        jarvis.speak(response)
        continue


    # ---------------- YOUTUBE ---------------- #

    if "play" in command_lower:

        video = (
            command_lower
            .replace("play", "", 1)
            .replace("on youtube", "")
            .strip()
        )

        browser.search_youtube(video)

        response = f"Playing {video} on YouTube."

        print("\nJarvis :", response)
        jarvis.speak(response)
        continue

    # ---------------- AI ---------------- #

    answer = brain.ask(command)
    if not answer:
        continue
    print("\nJarvis :", answer)
    jarvis.speak(answer)