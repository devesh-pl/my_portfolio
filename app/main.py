from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="My Portfolio")

# Allow all origins for now (change to your domain later)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Root endpoint → serve the main HTML page
@app.get("/")
def read_root():
    return FileResponse("app/static/index.html")

# Example API endpoint to list projects
@app.get("/api/projects")
def get_projects():
    return [
        {"title": "AI Note-Taking Assistant", "description": "Organizes lectures with summaries."},
        {"title": "Predictive Maintenance IoT", "description": "ESP32 + ML for motor health tracking."}
    ]
