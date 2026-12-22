import time
from Base_model import ChatBot
import streamlit as st


def init_session_states():
        if "res" not in st.session_state:
                st.session_state.res=[]
        if "Bot" not in st.session_state:
                st.session_state.Bot = ChatBot()

 
# here the res is a list containing of the dict which has two fields which are role and content. these are the keys               

def handling_user_input():
        if prompt :=st.chat_input(" Have fun with the Ro B0t"):
                st.session_state.res.append({"role" : "user" , "content":prompt})
                bot_response = st.session_state.Bot.chat(prompt)
                responce = f"Ro B0t: {bot_response}"
                with st.chat_message("user"):
                        st.markdown(prompt)
                with st.chat_message("assistant"):
                        st.write_stream(res_gen(responce))
                st.session_state.res.append({"role" : " user" , "content" : responce}) 


def res_gen(res):
        for i in res.split(" "):
                yield i + " "
                time.sleep(0.03)

def display_response(): # Defines the function that draws past chat bubbles.
        for msg in st.session_state.res: #  Picks up each saved message from your history list, one by one, from oldest to newest.
                with st.chat_message(msg["role"]): #Draws a chat bubble on the screen. If "role" is "user", it gives a human icon; if "assistant", it gives a robot icon.
                        st.markdown(msg["content"]) # Writes the actual words inside that chat bubble (and formats bold text, lists, or emojis nicely).

        
               
def layout():
        st.title("  what you like to know ? ",text_alignment="center")
        st.write(" Ask any query  !")
        display_response()
        handling_user_input()
        
        
init_session_states()
layout()