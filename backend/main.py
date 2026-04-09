from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

scores = []

class Score(BaseModel):
    score: int

@app.post("/save-score")
def save_score(data: Score):
    scores.append(data.score)
    return {"message": "Score saved"}

@app.get("/leaderboard")
def leaderboard():
    return {"leaderboard": sorted(scores, reverse=True)}
