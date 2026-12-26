import dotenv
import os
from openai import OpenAI
import tiktoken
from transformers import AutoTokenizer
import time
dotenv.load_dotenv()
api_key=os.getenv("API_KEY")


class ChatBot:
     def __init__(self, api_key):
        self.client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

        self.messages =[
        {
        "role": "system",
        "content": """You are a helpful assistant. Your name Ella.
         indroduce yourself as Ella in first message and answer the questions in a friendly manner."""
         }
        ]
        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0

        self.iterations = 0
     
    
     def trim_messages(self, max_number=4):
      
      if len(self.messages) > max_number:
        system_message =  [m for m in self.messages if m['role'] == 'system']
        other_message = [m for m in self.messages if m['role'] != 'system']
        trim_messages = other_message[-max_number:]
        self.messages = [*system_message, *trim_messages]

     def summarize_messages(self):
      if self.iterations % 5 != 0:
         return
      system_message =  [m for m in self.messages if m['role'] == 'system']
      other_message = [m for m in self.messages if m['role'] != 'system']
      early_messages, last_messages = (other_message[0:5], other_message[5:])
      response = self.client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
         {
          'role': 'system',
          'content':'Summarize these messages consisely and keep the context for future messages. Do not include any personal information or sensitive data in the summary.'
         },*early_messages,
        ]
      
      )
      summarize_message = {
         'role':'system',
         'content':f"This is the summary of early 5 messages: {response.choices[0].message.content}"
      }
      self.messages = [*system_message, summarize_message, *last_messages]
      print("Summarization Completed succesfully.")

     def bot(self, message):


      self.messages.append({'role':'user', 'content':message})
      response = self.client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=self.messages,
        stream=True
      )
      message_text = ""
      for text in response:

         if text.choices:

            delta = text.choices[0].delta.content
            if delta:

               print(delta, end='', flush=True)
               message_text += delta
               time.sleep(0.05)
         if text.usage:
           
            self.total_tokens += text.usage.total_tokens
            self.input_tokens += text.usage.prompt_tokens
            self.output_tokens += text.usage.completion_tokens

      print() 

    
      self.messages.append({'role':'assistant', 'content':message_text})
      # self.trim_messages()
      self.summarize_messages()
      return message_text
     def chat(self):
        encoding = AutoTokenizer.from_pretrained("meta-llama/Llama-3.1-8B")
        while True:
         self.iterations += 1
         user_input=input("what's in your mind? for exit type 'exit' or 'quit' ").strip().lower()
         if user_input in ["exit", "quit"]:
            print("Exiting the chat. Goodbye!")
            break
         inputlenght = len(encoding.encode(user_input))
         if inputlenght > 10:
            print("Input is too long. Please enter a shorter message.")
            continue
         if(self.total_tokens > 10000):
            print("Token limit exceeded. Ending the chat session.")
            break
         bot_response=self.bot(user_input)
         print("Bot:", bot_response)
     def report(self):
      for msg in self.messages:
         print(msg)
      print(f"Total tokens used in this session: {self.total_tokens}")
      print(f"Total cost: ${ (self.input_tokens * 0.04 + self.output_tokens * 0.08) / 1_000_000 }")


def main():
   chat_bot = ChatBot(api_key)
   chat_bot.chat()
   chat_bot.report()

    

if __name__ == "__main__":
    main()