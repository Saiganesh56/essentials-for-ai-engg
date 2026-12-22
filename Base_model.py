from dotenv import load_dotenv
from pydantic_ai import Agent

load_dotenv()

class ChatBot:
        def __init__(self) -> None:
                self.ch = Agent(model="google:gemini-3.1-flash-lite", system_prompt=''' 
                                be professional and be consize while answering the questions and make sure you
                                ends with valuble question  with in thsi convo not like seperate and be in 
                                the existing topic dont go out of the topic and make the interaction valuable 
                                and give them an intresting lead at the prevous end also if hte topic has vast content
                                go with your hand make a log matter and make the content more iontresting introduse more tpoics in
                                that particulor content ''')
                
                self.result = None
                
        def chat(self, prompt:str) :
                message_history = self.result.all_messages() if self.result else None
                
                self.result = self.ch.run_sync(prompt, message_history=message_history)
                
                return f"{self.result.output}"


# if __name__ =="__main__":
#         chat = ChatBot()
#         c = chat.chat(" who is the open ai ceo ")
#         print(c)
#         c = chat.chat(" what is my prevous question ")
#         print(c)