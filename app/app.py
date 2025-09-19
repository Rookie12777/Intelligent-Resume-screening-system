from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from . import routes

# Create the main FastAPI application instance
app = FastAPI(
    title="Intelligent Resume Screening System",
    description="An advanced system for parsing, matching, and summarizing resumes.",
    version="1.0.0"
)

# Mount the 'static' directory to serve CSS, JS, and images
# This allows the HTML to find your 'styles.css' file
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Include the API routes defined in routes.py
# This tells our app to use the new code that serves the HTML page
app.include_router(routes.router)

# NOTICE: The old @app.get("/") function that returned the JSON message is GONE.
# This is the critical change.