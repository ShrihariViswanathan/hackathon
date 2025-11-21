# backend/routes/scan_url.py (or a helper file)
import matplotlib.pyplot as plt
from pathlib import Path
import json
from datetime import datetime

HIST_DIR = Path("storage/histograms")
HIST_DIR.mkdir(parents=True, exist_ok=True)

def generate_review_histogram(play_data: dict):
    """Generate histogram image from review histogram data and save to disk."""
    reviews = play_data.get("histogram")
    if not reviews:
        return None

    labels = ['1★', '2★', '3★', '4★', '5★']
    counts = reviews

    # Plot
    plt.figure(figsize=(6,4))
    plt.bar(labels, counts, color='skyblue')
    plt.title(f"Reviews for {play_data.get('title', 'Unknown')}")
    plt.xlabel("Rating")
    plt.ylabel("Count")
    plt.tight_layout()

    # Save file
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"hist_{play_data.get('appId', 'unknown')}_{timestamp}.png"
    file_path = HIST_DIR / filename
    plt.savefig(file_path)
    plt.close()

    return str(file_path)
