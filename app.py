import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# ------------------ SETUP ------------------

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="ManyMe", layout="centered")

# ------------------ HELPERS ------------------

def load_persona(name):
    with open(f"personas/{name}.txt", "r", encoding="utf-8") as f:
        return f.read()

def get_response(persona_text, chat_history):
    messages = [{"role": "system", "content": persona_text}]

    for sender, msg in st.session_state.chat:
        role = "user" if sender == "user" else "assistant"
        messages.append({"role": role, "content": msg})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.95,
        max_tokens=500
    )

    return response.choices[0].message.content

# ------------------ STATE (ONLY ONCE) ------------------

if "chat" not in st.session_state:
    st.session_state.chat = []

# ------------------ UI ------------------

st.sidebar.title("Choose Personality")
persona = st.sidebar.selectbox(
    "Personality",
    ["nice", "rude", "sassy", "nerd"]
)

persona_text = load_persona(persona)

st.title("🤖 ManyMe — Multi-Personality AI Chatbot")

# 🔑 RENDER CHAT FIRST (from state only)
for role, msg in st.session_state.chat:
    st.chat_message(role).write(msg)

# 🔑 INPUT LAST
user_input = st.chat_input("Say something...")

if user_input:
    # 1️⃣ append user
    st.session_state.chat.append(("user", user_input))

    # 2️⃣ generate reply using FULL history
    with st.spinner("Thinking..."):
        reply = get_response(persona_text, st.session_state.chat)

    # 3️⃣ append assistant
    st.session_state.chat.append(("assistant", reply))

    # 4️⃣ FORCE rerun so UI refreshes with updated state
    st.rerun()
