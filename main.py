from dotenv import load_dotenv 
import os
from fastapi import FastAPI 
import google.generativeai as genai
from pydantic import BaseModel

load_dotenv()
API_key = os.getenv('gemini')

genai.configure(api_key= API_key)
model = genai.GenerativeModel('gemini-2.5-flash')

app = FastAPI()

class ChatRequest(BaseModel):
    message:str

class ChatResponse(BaseModel):
    reply : str

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(data: ChatRequest):
    try:
        response = model.generate_content(data.message)
        return {"reply": response.text}
    except Exception as e:
        print("GEMINI ERROR:", e)   
        raise e


