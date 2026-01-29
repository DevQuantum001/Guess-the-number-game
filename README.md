# 🎮 Guess The Number Game (Python)

A console-based number guessing game built in Python with:
- Multiple difficulty levels
- Persistent leaderboard
- Best-score tracking per player
- Clean modular architecture

This project was built to practice **Python fundamentals, Git, project structure, and persistence**.

---

## 🚀 Features

- 🎯 Three difficulty levels:
  - Easy (1–20)
  - Medium (1–100)
  - Hard (1–500)
- 🧠 Smart hints (even/odd, prime, range)
- 🏆 Persistent leaderboard using JSON
- 📈 Best score updates only (no overwrites)
- 🔁 Replay support
- 🧩 Modular, readable codebase

---

## 🗂️ Project Structure

my-first-project/
├── main.py
├── game.py
├── levels.py
├── storage.py
├── data/
│ └── leaderboard.json
├── .gitignore
└── README.md

---

### 1️⃣ Clone the repository
```bash
git clone <repo-url>
cd my-first-project

🏆 Leaderboard Logic
- Each player has separate scores per difficulty
- Scores are updated only if the new score is better
- Stored permanently in data/leaderboard.json

Example:

json
Copy code
{
  "anika": {
    "easy": 95,
    "medium": 90,
    "hard": 40
  }
}
🧠 Learning Outcomes
- Python functions & modules
- File handling (JSON)
- Game logic & conditionals
- Git & version control
- Project structuring
- Defensive programming

🔮 Future Improvements
- Leaderboard sorting
- Player authentication
- GUI (Tkinter / Pygame)
- Database backend
- Web version (Flask)

👤 Author
Built with discipline and curiosity 🚀
Ansh

📜 License
This project is open-source and free to use.

## 🔐 `.gitignore` (Confirm This Exists)

```gitignore
# Python
__pycache__/
*.pyc

# Virtual Environment
venv/

# VS Code
.vscode/

# OS files
.DS_Store
Thumbs.db

# Logs
*.log
