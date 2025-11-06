#  **Startup Tank**

> *A Startup Competition Simulator inspired by Shark Tank — built in Python.*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Improving-blueviolet.svg)]()
[![Made with ♥](https://img.shields.io/badge/Made%20with-♥-red.svg)]()

---

## 💡 **Overview**

**Startup Tank** is a console-based simulation where players register fictional startups that compete through multiple rounds of challenges — all inspired by the *Shark Tank* concept.

Players take on the role of a tournament host, choosing events that impact each startup’s score while the “sharks” evaluate performances with personality, humor, and occasional harshness.

🎯 The goal: **guide your startups to survive the tournament waters and crown the ultimate champion!**

---

## 🔑 **Key Features**

✔ Register up to **8 startups** with custom names, slogans, and founding years

✔ Dynamic **event system** affecting each startup’s score

✔ **Shark judges** with unique personalities and preferences

✔ **Tournament stages:** quarter-finals → semi-finals → finals

✔ **Automatic ranking** and **Report generation** at the end

✔ Persistent storage — startups are **saved between executions**

✔ Rich terminal experience with emojis and narrative feedback

---

## ⚙️ **Installation & Setup**

1. **Clone this repository**

   ```bash
   git clone https://github.com/seuusuario/startup-tank.git
   cd startup-tank
   ```

2. **(Optional) Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   # Windows
   .\.venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   > 💬 *No external dependencies — only Python standard library.*

4. **Run the game**

   ```bash
   python src/main.py
   ```

---

## 📂 **Project Structure**

```
startuptank/
├── src/
│   ├── main.py             # main program loop
│   ├── menu.py             # main and management menus
│   ├── registration.py     # startup registration logic
│   ├── tournament.py       # tournament and battle flow
│   ├── shark.py            # shark logic and feedback
│   ├── report.py           # final results table and report
│   └── persistence.py      # data storage (JSON)
│
├── data/
│   └── startups.txt        # auto-created file with saved startups
│
├── README.md
└── requirements.txt
```

---

## 🧭 **How to Play**

1. Launch the game:

   ```bash
   python src/main.py
   ```

2. From the **Main Menu**:

   * [1] Register new startups
   * [2] Begin the Startup Tournament
   * [3] Manage existing entries (delete or reset)
   * [4] Exit

3. During a match, select events such as:

   ```
   [1] Convincing pitch (+6 pts)
   [2] Product with bugs (-4 pts)
   [3] Good user traction (+3 pts)
   [4] Angry investor (-6 pts)
   [5] Fake news in pitch (-8 pts)
   ```

4. The **sharks react dynamically** based on their personalities.

5. Win rounds, reach the finals, and view the **Final Report** 🏆

---

## 📤  **Example Output**

```
[🌊 ROUND 2 — 4 startups are ready to face the sharks...]

🔷 NovaTech (Points: 72)
     VS
🔶 EcoWave (Points: 68)

🦈 Today's Shark: Ivan
🎯 Likes: pitch | ❌ Dislikes: bugs

Available events:
[1] Convincing pitch (+6 pts)
[2] Product with bugs (-4 pts)
[3] Good user traction (+3 pts)
[4] Angry investor (-6 pts)
[5] Fake news in pitch (-8 pts)
[0] Finish evaluation
```

💬 *Ivan*: “You didn’t deliver — you owned the stage. That’s shark material.”

#### 🏅 **NovaTech** swims to the semi-finals!

## 📊 **End-of-Tournament Report Example**


### FINAL RESULTS

| 🏅 Rank | Startup Name | Score | Pitch | Bugs | Traction | Investor | Fake |
|:--------|:--------------|:------:|:------:|:------:|:----------:|:----------:|:------:|
| 🥇 1º   | **NovaTech**  | 145   | 3 | 0 | 4 | 1 | 0 |
| 🥈 2º   | **EcoWave**   | 132   | 2 | 1 | 3 | 0 | 1 |
| 🥉 3º   | **CodeCoral** | 118   | 1 | 0 | 2 | 0 | 0 |

---

🏆 **And the Champion is... NovaTech!** 🏆  
📣 **Champion's Slogan:** “Building waves in the tech sea!”  
🌟 **Rising Startup:** *EcoWave* with **4 approvals!** 🏅

---

## 💻 **Technical Highlights**

* Fully modularized and PEP8-compliant codebase
* Includes type hints and docstrings for clarity
* Separation of concerns (`main`, `registration`, `report`, etc.)
* Simple JSON-based data persistence
* Interactive CLI with consistent UX design

---

## 📚 **What I Learned**

* Structuring larger Python projects using modules
* Handling user input safely and intuitively
* Persisting data with JSON and file I/O
* Designing clean, readable, and fun terminal interfaces
* Applying PEP8 conventions and isort formatting
---

## 🧱 **Next Steps (Future Enhancements)**

-  Implement user interface
- Integrate a database (e.g., SQLite, MySQL or PostgreSQL)
- Add unit tests for core modules

---

## 🖋 **Author**

**Graziella B. Fonseca**
💌 [grazi.dibf@gmail.com](mailto:grazi.dibf@gmail.com)
💼 [LinkedIn](https://www.linkedin.com/in/graziella-di-braga-da-fonseca)
📁[GitHub](https://github.com/grazidibf)

---

## 🪪 **License**

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 💬 Final note

 > This project was built as part of my programming learning journey and reflects my passion for Python, storytelling, and user experiences.

 Thank you for taking the time to check it out! 🙏

---
