import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os. getenv("Groq api keys"))