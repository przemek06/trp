import google.generativeai as genai
import os

GEMINI_API_KEY = ""
MODEL = "gemini-2.5-flash"

genai.configure(api_key=GEMINI_API_KEY)

def create_chat_session(system_instruction=None):
    model = genai.GenerativeModel(
        MODEL,
        system_instruction=system_instruction
    )
    return model.start_chat()

def send_message(chat, prompt):
    response = chat.send_message(prompt)
    return response.text