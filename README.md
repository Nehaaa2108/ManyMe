# ManyMe — Multi-Personality AI Chatbot

ManyMe is a web-based AI chatbot that adapts its communication style based on the selected personality. Instead of changing *what* is answered, it changes *how* the answer is delivered.

Live App: [https://manyme-chatbot.streamlit.app](https://manyme-chatbot.streamlit.app)

---

## Overview

ManyMe allows users to choose how they want the AI to respond:

* **Nerd** — Step-by-step, concept-focused explanations
* **Nice** — Calm, supportive, and encouraging responses
* **Sassy** — Playful, sarcastic, and energetic tone
* **Rude** — Blunt and brutally honest responses (opt-in)

The goal is to explore personality-driven AI interactions while keeping answers factually consistent.

---

## Tech Stack

* Streamlit (UI)
* Python
* LLaMA-3.3-70B via Groq
* Prompt-based personality control using external `.txt` files
* Streamlit Community Cloud for deployment

---

## Project Structure

```
ManyMe/
├── app.py
├── requirements.txt
├── personas/
│   ├── nerd.txt
│   ├── nice.txt
│   ├── sassy.txt
│   └── rude.txt
└── README.md
```

---

## Running Locally

```bash
git clone https://github.com/Nehaaa2108/ManyMe.git
cd ManyMe
pip install -r requirements.txt
streamlit run app.py
```

Set the environment variable `GROQ_API_KEY` before running.

---

## Author

Neha S
BTech AIML Student
GitHub: [https://github.com/Nehaaa2108](https://github.com/Nehaaa2108)
