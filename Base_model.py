import os

from dotenv import load_dotenv
from pydantic_ai import Agent

load_dotenv()


try:
        import streamlit as st

        if "GOOGLE_API_KEY" not in os.environ:
                os.environ["GOOGLE_API_KEY"] = str(
                        st.secrets["GOOGLE_API_KEY"]
                )
except (ImportError, KeyError):
        pass


class ChatBot:

        def __init__(self) -> None:
                self.chat_bot = Agent(model="google:gemini-3.5-flash-lite", system_prompt=" be professional and concise very articulate and ends with a valuable questions most importantly be meaningful and also clear all the doubts end with the relevant  which will make an impact !")
                self.result = None
        
        
        def chat(self, prompt) -> str:
                memory = self.result.all_messages() if self.result else None
                self.result =  self.chat_bot.run_sync(prompt , message_history=memory)
                return f" bot:{self.result.output}"