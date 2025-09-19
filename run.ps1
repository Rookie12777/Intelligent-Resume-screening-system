# This script starts the FastAPI web server.
# The --reload flag makes the server restart automatically when you save code changes.
uvicorn app.app:app --reload