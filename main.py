from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend calls
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Backend is live!"}

@app.get("/summarize")
def summarize(text: str):
    # Dummy summarizer — replace with your AI later
    summary = text[:75] + "..." if len(text) > 75 else text
    return {"summary": summary}
