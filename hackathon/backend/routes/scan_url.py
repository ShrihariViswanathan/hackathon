# backend/routes/scan_url.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..services.scoring_connector import call_scoring_engine
from ..services.url_scraper import fetch_playstore_metadata
from .evidence import generate_evidence
from ...analysis_engine.generate import generate_review_histogram  # new import



router = APIRouter()

class URLScanRequest(BaseModel):
    url: str

@router.post("/")
async def scan_url(req: URLScanRequest):
    pkg = req.url
    play_data = fetch_playstore_metadata(pkg)
    if not play_data:
        raise HTTPException(status_code=404, detail="Play Store metadata not available")
    
    score = call_scoring_engine(play_data)
    result = {
        "package": play_data.get("appId", pkg),
        "score": score
    }

    evidence = await generate_evidence(result)
    
    # Generate histogram PNG
    histogram_file = generate_review_histogram(play_data)
    print(result)

    return {
        "scan_result": result,
        "evidence": evidence,
        "review_histogram_file": histogram_file
    }
