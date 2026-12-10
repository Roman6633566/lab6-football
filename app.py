from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Football Match API", description="Сервис для учета футбольных матчей")

class Match(BaseModel):
    id: int
    home_team: str
    away_team: str
    home_score: int
    away_score: int

matches_db = []
match_id_counter = 1

@app.post("/matches/", response_model=Match)
def add_match(match: Match):
    global match_id_counter
    match.id = match_id_counter
    match_id_counter += 1
    matches_db.append(match)
    return match

@app.get("/matches/", response_model=List[Match])
def get_matches():
    return matches_db

@app.get("/matches/{match_id}", response_model=Match)
def get_match(match_id: int):
    for match in matches_db:
        if match.id == match_id:
            return match
    raise HTTPException(status_code=404, detail="Match not found")