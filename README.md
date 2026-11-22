# 🤖 JARVIS AI – Personal Voice Assistant

A Python-based personal AI voice assistant inspired by J.A.R.V.I.S. from Iron Man. Designed to bring together voice interaction, AI-powered conversations, memory, and desktop automation in one assistant.

## ✨ Features

- **Voice Interaction:** Listen to voice commands and respond through speech.
- **Wake Word Detection:** Activate the assistant using the configured wake word.
- **AI Conversations:** Integrate with an AI language model for intelligent responses.
- **Desktop Automation:** Automate supported applications, browser actions, folders, and system operations.
- **Memory Management:** Includes a dedicated memory module.
- **Graphical User Interface:** A dedicated UI module for interacting with the assistant.
- **Configurable Personality:** Customize the assistant's name, owner, voice, language, and personality.

## 🛠️ Technologies Used

- Python
- Ollama
- Llama 3.2 (3B)
- Speech processing
- Python automation libraries

## 📁 Project Structure

```text
JARVIS-AI/
│
├── assistant/       # Voice, speech, wake word and AI logic
├── automation/      # Application, browser, folder and system automation
├── memory/          # Memory management
├── ui/              # User interface
│
├── app.py           # Application entry point
├── config.py        # Assistant configuration
├── requirements.txt # Python dependencies
├── .env.example     # Example environment configuration
└── .gitignore       # Git ignored files
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/gitvaibhavi/JARVIS-AI.git
```

### 2. Navigate to the project

```bash
cd JARVIS-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create your `.env` file using the example:

```powershell
Copy-Item .env.example .env
```

Edit `.env` with your own configuration values.

### 6. Set up the AI model

Install [Ollama](https://ollama.com/) and download the configured model:

```bash
ollama pull llama3.2:3b
```

Ensure Ollama is running before launching the assistant.

### 7. Run JARVIS

```bash
python app.py
```

## ⚙️ Configuration

Customize the assistant through `config.py` and environment variables.

Available settings include:

- Assistant name
- Owner and creator names
- AI model
- Voice preference
- Language
- Wake word
- Assistant personality

Keep personal information and secret credentials in your local `.env` file. Never commit that file to GitHub.

## 🔮 Future Improvements

- Improved natural language understanding
- More desktop automation capabilities
- Enhanced long-term memory
- Multilingual voice interaction
- Additional AI integrations

## 👩‍💻 Author

**Vaibhavi Parmar**

GitHub: [@gitvaibhavi](https://github.com/gitvaibhavi)

## 📌 Project Status

Currently under development. New features and improvements are being added progressively.

---

⭐ If you find this project interesting, consider giving the repository a star!
