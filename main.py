from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ai import analyze_student

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Backend Working"}

@app.post("/analyze")
def analyze(student: dict):

    result = analyze_student(student)

    return {
        "analysis": result
    }