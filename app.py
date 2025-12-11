from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from summarizer_engine import engine

app = FastAPI(title="AI Chat Summarizer")

# Mount static files for UI
app.mount("/static", StaticFiles(directory="static"), name="static")

class TextRequest(BaseModel):
    text: str

@app.post("/summarize")
async def get_summary(request: TextRequest):
    if not request.text:
        raise HTTPException(status_code=400, detail="No text provided")
    
    try:
        summary = engine.summarize(request.text)
        return {"summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "API is running. Go to /static/index.html to use the UI."}