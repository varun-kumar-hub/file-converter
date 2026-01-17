import uvicorn
import sys
import os

if __name__ == "__main__":
    print(f"Starting server with Python: {sys.executable}")
    # Add cwd to path to ensure modules are found
    sys.path.append(os.getcwd())
    
    # Run uvicorn programmatically
    # We disable reload for now to verify if it works without that variable.
    # Reload often spawns new processes which might lose the venv context on Windows if not careful.
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
