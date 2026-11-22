import subprocess

class AppAutomation:

    # ---------------- OPEN APPS ---------------- #

    def open_app(self, app):

        app = app.lower()

        try:

            # Browsers
            if app == "chrome":
                subprocess.Popen(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

            elif app == "edge":
                subprocess.Popen("msedge.exe")

            # Windows Apps
            elif app == "calculator":
                subprocess.Popen("calc.exe")

            elif app == "calendar":
                subprocess.Popen(
                    "explorer.exe shell:AppsFolder\\microsoft.windowscommunicationsapps_8wekyb3d8bbwe!microsoft.windowslive.calendar",
                    shell=True,
                )

            elif app == "camera":
                subprocess.Popen("start microsoft.windows.camera:", shell=True)

            elif app == "clock":
                subprocess.Popen("start ms-clock:", shell=True)

            elif app == "cmd":
                subprocess.Popen("cmd.exe")

            elif app == "powershell":
                subprocess.Popen("powershell.exe")

            elif app == "paint":
                subprocess.Popen("mspaint.exe")

            elif app == "notepad":
                subprocess.Popen("notepad.exe")

            elif app == "explorer":
                subprocess.Popen("explorer.exe")

            elif app == "desktop":
                subprocess.Popen("explorer %USERPROFILE%\\Desktop", shell=True)

            elif app == "disk cleanup":
                subprocess.Popen("cleanmgr.exe")

            elif app == "weather":
                subprocess.Popen(
                    "explorer.exe shell:AppsFolder\\Microsoft.BingWeather_8wekyb3d8bbwe!App",
                    shell=True,
                )

            elif app == "media player":
                subprocess.Popen(
                    "explorer.exe shell:AppsFolder\\Microsoft.ZuneMusic_8wekyb3d8bbwe!Microsoft.ZuneMusic",
                    shell=True,
                )

            elif app == "magnifier":
                subprocess.Popen("magnify.exe")

            elif app == "whatsapp":
                subprocess.Popen(
                    "explorer.exe shell:AppsFolder\\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App",
                    shell=True,
                )

            # Office
            elif app == "word":
                subprocess.Popen("winword.exe")

            elif app == "excel":
                subprocess.Popen("excel.exe")

            elif app == "powerpoint":
                subprocess.Popen("powerpnt.exe")

            # Development
            elif app == "vscode":
                subprocess.Popen("code")

            elif app == "android studio":
                subprocess.Popen("studio64.exe")

            elif app == "eclipse":
                subprocess.Popen("eclipse.exe")

            else:
                return False

            return True

        except Exception:
            return False

    # ---------------- CLOSE APPS ---------------- #

    def close_app(self, app):

        app = app.lower()

        try:

            processes = {

                # Browsers
                "chrome": "chrome.exe",
                "edge": "msedge.exe",

                # Windows Apps
                "calculator": "CalculatorApp.exe",
                "paint": "mspaint.exe",
                "notepad": "notepad.exe",
                "cmd": "cmd.exe",
                "powershell": "powershell.exe",
                "camera": "WindowsCamera.exe",
                "weather": "BingWeather.exe",
                "media player": "MediaPlayer.exe",
                "magnifier": "Magnify.exe",
                "whatsapp": "WhatsApp.exe",

                # Office
                "word": "WINWORD.EXE",
                "excel": "EXCEL.EXE",
                "powerpoint": "POWERPNT.EXE",

                # Development
                "vscode": "Code.exe",
                "android studio": "studio64.exe",
                "eclipse": "eclipse.exe",
            }

            # Explorer/Desktop
            if app in ["explorer", "desktop"]:
                subprocess.run(
                    "taskkill /F /IM explorer.exe",
                    shell=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                return True

            # Apps that cannot be closed by taskkill because they are system UWP apps
            if app in ["calendar", "clock"]:
                return False

            if app in processes:

                subprocess.run(
                    f'taskkill /F /IM {processes[app]}',
                    shell=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )

                return True

            return False

        except Exception:
            return False