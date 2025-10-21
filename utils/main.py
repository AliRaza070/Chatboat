from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
from google.generativeai import GenerativeModel, list_models





def chatbot_model(promt):
   load_dotenv()
   model=ChatGoogleGenerativeAI(model="models/gemini-flash-latest",api_key=os.getenv("GOOGLE_API_KEY"))
   results=model.invoke(promt)
   output=(results.content)
   return output

