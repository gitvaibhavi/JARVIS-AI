import webbrowser
import urllib.parse

class BrowserAutomation:

    def open_website(self, site):

        site = site.lower()

        websites = {

            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "github": "https://github.com",
            "gmail": "https://mail.google.com",
            "chatgpt": "https://chatgpt.com",
            "linkedin": "https://www.linkedin.com",
            "instagram": "https://www.instagram.com",
            "facebook": "https://www.facebook.com",
            "twitter": "https://x.com",
            "amazon": "https://www.amazon.in",
            "flipkart": "https://www.flipkart.com",
            "spotify": "https://open.spotify.com"

        }

        if site in websites:
            webbrowser.open(websites[site])
            return True

        return False

    def search_google(self, query):

        url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
        webbrowser.open(url)

    def search_youtube(self, query):

        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
        webbrowser.open(url)