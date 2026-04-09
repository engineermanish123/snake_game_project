from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Optional
import json
import os
from datetime import datetime
import uvicorn

app = FastAPI(title="Snake Game API", description="Complete Snake Game with Backend")

# Database file path
DB_FILE = "game_data.json"

# Initialize database
def init_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, 'w') as f:
            json.dump({
                "scores": [],
                "players": {},
                "game_configs": {
                    "initial_speed": 100,
                    "speed_increment": 5,
                    "max_speed": 50,
                    "grid_size": 20,
                    "canvas_size": 400
                }
            }, f)

def load_data():
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# Pydantic models
class Score(BaseModel):
    player_name: str
    score: int
    timestamp: Optional[str] = None

class Player(BaseModel):
    name: str
    high_score: int = 0
    games_played: int = 0
    total_score: int = 0

class GameConfig(BaseModel):
    initial_speed: int = 100
    speed_increment: int = 5
    max_speed: int = 50
    grid_size: int = 20
    canvas_size: int = 400

# Initialize database on startup
init_db()

@app.get("/favicon.ico")
async def favicon():
    """Return empty response for favicon"""
    return {"message": "No favicon"}

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the game frontend"""
    # Read the next-level HTML file
    try:
        with open("next_level_game.html", "r", encoding="utf-8") as f:
            html_content = f.read()
    except FileNotFoundError:
        # Fallback to basic HTML if file doesn't exist
        html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Snake Game</title>
</head>
<body>
    <h1>Snake Game</h1>
    <p>Game file not found. Please check next_level_game.html exists.</p>
</body>
</html>
        """
    
    return HTMLResponse(content=html_content)

# API Endpoints
@app.post("/save-score")
async def save_score(score: Score):
    """Save a player's score"""
    try:
        data = load_data()
        
        # Add timestamp if not provided
        if not score.timestamp:
            score.timestamp = datetime.now().isoformat()
        
        # Add score to leaderboard
        data["scores"].append({
            "player_name": score.player_name,
            "score": score.score,
            "timestamp": score.timestamp
        })
        
        # Update player stats
        player_name = score.player_name
        if player_name not in data["players"]:
            data["players"][player_name] = {
                "name": player_name,
                "high_score": 0,
                "games_played": 0,
                "total_score": 0
            }
        
        player = data["players"][player_name]
        player["games_played"] += 1
        player["total_score"] += score.score
        if score.score > player["high_score"]:
            player["high_score"] = score.score
        
        # Keep only top 100 scores
        data["scores"] = sorted(data["scores"], key=lambda x: x["score"], reverse=True)[:100]
        
        save_data(data)
        return {"message": "Score saved successfully", "high_score": player["high_score"]}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/leaderboard")
async def get_leaderboard():
    """Get the leaderboard"""
    try:
        data = load_data()
        sorted_scores = sorted(data["scores"], key=lambda x: x["score"], reverse=True)
        return {"leaderboard": sorted_scores[:10]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/player/{player_name}")
async def get_player_stats(player_name: str):
    """Get player statistics"""
    try:
        data = load_data()
        if player_name not in data["players"]:
            data["players"][player_name] = {
                "name": player_name,
                "high_score": 0,
                "games_played": 0,
                "total_score": 0
            }
            save_data(data)
        
        return data["players"][player_name]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/players")
async def get_all_players():
    """Get all players sorted by high score"""
    try:
        data = load_data()
        players = list(data["players"].values())
        sorted_players = sorted(players, key=lambda x: x["high_score"], reverse=True)
        return {"players": sorted_players}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/game-config")
async def get_game_config():
    """Get game configuration"""
    try:
        data = load_data()
        return data["game_configs"]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/game-config")
async def update_game_config(config: GameConfig):
    """Update game configuration"""
    try:
        data = load_data()
        data["game_configs"].update(config.dict())
        save_data(data)
        return {"message": "Configuration updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/scores/{player_name}")
async def delete_player_scores(player_name: str):
    """Delete all scores for a player"""
    try:
        data = load_data()
        data["scores"] = [score for score in data["scores"] if score["player_name"] != player_name]
        
        if player_name in data["players"]:
            data["players"][player_name]["high_score"] = 0
            data["players"][player_name]["games_played"] = 0
            data["players"][player_name]["total_score"] = 0
        
        save_data(data)
        return {"message": f"All scores for {player_name} deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/reset-all-data")
async def reset_all_data():
    """Reset all game data - clear scores and players"""
    try:
        data = load_data()
        data["scores"] = []
        data["players"] = {}
        save_data(data)
        return {"message": "All game data has been reset successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
async def get_game_stats():
    """Get overall game statistics"""
    try:
        data = load_data()
        total_games = len(data["scores"])
        total_players = len(data["players"])
        avg_score = sum(score["score"] for score in data["scores"]) / total_games if total_games > 0 else 0
        
        return {
            "total_games": total_games,
            "total_players": total_players,
            "average_score": round(avg_score, 2),
            "highest_score": max((score["score"] for score in data["scores"]), default=0)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    print("🚀 Starting Snake Game Server...")
    print("📁 Database file: game_data.json")
    print("🌐 Server will be available at: http://localhost:8000")
    print("🎮 Game will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
