import json
from pathlib import Path
from fastapi import APIRouter, HTTPException


router = APIRouter(
    prefix="/github",
    tags=["GitHub Analytics"]
)

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


@router.get("/analytics/{username}")
def get_github_analytics(username: str):
    summary_file = DATA_DIR / f"{username}_activity_summary.json"

    if not summary_file.exists():
        raise HTTPException(
            status_code=404,
            detail="Analytics data not found. Run the analytics script first."
        )

    with open(summary_file, "r", encoding="utf-8") as file:
        analytics = json.load(file)

    return analytics
    