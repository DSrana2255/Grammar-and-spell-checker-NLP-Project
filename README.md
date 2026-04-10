📘 Grammar & Spell Checker (Flask + NLP)
🚀 Project Overview

The Grammar & Spell Checker is a web-based application built using Flask and Python NLP tools that automatically detects and corrects grammatical and spelling mistakes in text as well as uploaded files. It provides real-time correction using LanguageTool API, along with detailed mistake reporting.

This project is useful for students, writers, and professionals to improve writing quality and reduce language errors.

✨ Features
✍️ Real-time grammar and spell checking
📄 File upload support (TXT files)
🧠 Automatic text correction using NLP
❌ Detection of spelling mistakes
💡 Suggestions for correct words
📊 Displays total number of mistakes
🎨 Clean and responsive UI (Bootstrap + custom CSS)
⚡ Fast processing using LanguageTool engine
🛠️ Tech Stack
Frontend: HTML5, CSS3, Bootstrap 5
Backend: Flask (Python)
NLP Library: language-tool-python
Language: Python 3
📂 Project Structure
Grammar-and-Spell-Checker/
│
├── app.py
├── model.py
├── templates/
│   └── index.html
│
└── static/ (optional)
⚙️ How It Works
1️⃣ Input Processing
User enters text or uploads a file.
Flask receives the input via routes /spell or /grammar.
2️⃣ Grammar Checking Engine
The system uses LanguageTool (language_tool_python)
It detects:
Spelling errors
Grammar mistakes
Sentence structure issues
3️⃣ Error Detection
Each mistake is analyzed using:
Error position
Rule ID (e.g., MORFOLOGIK for spelling)
Suggested corrections
4️⃣ Auto Correction

The system generates corrected text using:

language_tool_python.utils.correct(text, matches)
5️⃣ Output Display
Corrected text is shown
List of mistakes with suggestions is displayed
Total error count is calculated
🧠 Core Algorithm (NLP Logic)

The system uses rule-based NLP correction:

Tokenization of input text
Grammar rule matching using LanguageTool
Pattern-based error detection
Suggestion ranking for corrections
Replacement of incorrect tokens
▶️ Installation & Setup
1. Clone the Repository
git clone https://github.com/DSrana2255/Grammar-and-spell-checker-NLP-Project
cd grammar-spell-checker
2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install Dependencies
pip install flask language-tool-python
4. Run the Application
python app.py
5. Open in Browser
http://127.0.0.1:5000/


🔮 Future Improvements
🌐 Multi-language support
🤖 AI-based contextual grammar correction (GPT-based)
📱 Mobile-friendly UI
📊 Error analytics dashboard
🔊 Voice-to-text input feature
👨‍💻 Author

Deepak Kumar Rana
📌 Final Year Project – Grammar & Spell Checker
💡 Built using Flask + NLP + LanguageTool

⭐ If you like this project

Give a ⭐ on the repository and feel free to contribute!
