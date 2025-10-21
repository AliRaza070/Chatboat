from fastapi import FastAPI, Form
from fastapi.responses import JSONResponse
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
import sqlite3, os
import time
import random






# --- Database setup ---
def init_db():
        conn = sqlite3.connect("chatbot.db")
        cursor = conn.cursor()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT UNIQUE,
            session_token TEXT UNIQUE,
            name TEXT
        )
        ''')

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            session_token TEXT,
            role TEXT,
            message TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        ''')

        conn.commit()
        conn.close()

init_db()


# -----------------------------
# Generate a custom session token 
# -----------------------------
def generate_session_token():
    timestamp = int(time.time())
    random_num = random.randint(1000, 9999)
    return f"user_{timestamp}_{random_num}"



# -----------------------------
# Get user ID if exists, else create a new one
# -----------------------------
def get_or_create_user(session_token):
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    # Check if user already exists
    cursor.execute("SELECT id FROM users WHERE session_token = ?", (session_token,))
    result = cursor.fetchone()

    if result:
        user_id = result[0]  # existing user
        print('exsisiting user id',user_id,"and sesson token is",session_token)
    else:
        # create new user
        cursor.execute("INSERT INTO users (session_token) VALUES (?)", (session_token,))
        conn.commit()
        user_id = cursor.lastrowid  # new user id
        print("new user id",user_id)

    conn.close()
    return user_id

def save_message(user_id, role, message):
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO chat_history (user_id, role, message) VALUES (?, ?, ?)",
        (user_id, role, message)
    )
    conn.commit()
    conn.close()


def load_chat_history(user_id):
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()
    cursor.execute("SELECT role, message FROM chat_history WHERE user_id=? ORDER BY timestamp", (user_id,))
    rows = cursor.fetchall()
    conn.close()

    # Convert to structured LangChain messages
    
    history = []
    for role, message in rows:
        if role == "human":
            history.append(HumanMessage(content=message))
        else:
            history.append(AIMessage(content=message))
    return history

