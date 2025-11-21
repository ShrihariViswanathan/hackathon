# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes.scan_url import router as scan_url_router

app = FastAPI(title="Fake App Detection API")

# Allow frontend origin
origins = [
    "http://127.0.0.1:5500",  # match exactly what your browser uses
    "http://localhost:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include your API router
app.include_router(scan_url_router, prefix="/api")

# Serve static files (histograms & evidence)
from fastapi.staticfiles import StaticFiles
app.mount("/storage", StaticFiles(directory="storage"), name="storage")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
