from dotenv import load_dotenv
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel, field_validator

class UserCreate(BaseModel):
    username: str
    password: str

    @field_validator("password")
    def validate_password(cls, value):
        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters long")
        if not any(char.isdigit() for char in value):
            raise ValueError("Password must contain at least one digit")
        if not any(char.isupper() for char in value):
            raise ValueError("Password must contain at least one uppercase letter")
        return value

load_dotenv()
app = FastAPI()
openai_client = OpenAI()

@app.get("/")
def root_controller():
    return {"status": "healthy"}

@app.get("/chat")
def chat_controller(prompt: str = "Inspire me"):
    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": "You're a helpful assistant."}, {"role": "user", "content": prompt}],
    )
    statement = response.choices[0].message.content
    return {"statement": statement}

@app.post("/users")
async def create_user_controller(user: UserCreate):
    # Here you would typically save the user to a database
    return {"username": user.name, "message": "User created successfully"}