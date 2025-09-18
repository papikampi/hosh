from fastapi import FastAPI
from pydantic import BaseModel
from gpt4all import GPT4All

app = FastAPI()

# بارگذاری مدل سبک
model = GPT4All("gpt4all-tiny.bin")

class Prompt(BaseModel):
    text: str

@app.post("/chat")
async def chat(prompt: Prompt):
    response = model.generate(prompt.text)
    return {"response": response}
