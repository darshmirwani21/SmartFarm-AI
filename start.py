#!/usr/bin/env python3
"""
Startup script for FarmLLM
"""

import subprocess
import sys
import time
import threading
import webbrowser
from pathlib import Path

def run_fastapi():
    """Run FastAPI server"""
    print(" Starting FastAPI server...")
    subprocess.run([sys.executable, "main.py"])

def run_streamlit():
    """Run Streamlit app"""
    print(" Starting Streamlit interface...")
    time.sleep(3)  # Wait for FastAPI to start
    subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])

def main():
    """Main startup function"""
    print(" Starting FarmLLM - Agricultural RAG System")
    print("=" * 50)
    
    # Check if .env file exists
    if not Path(".env").exists():
        print("  .env file not found. Please run setup.py first.")
        return
    
    # Check if virtual environment is activated
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print(" Virtual environment not activated. Please activate it first:")
        print("   Windows: venv\\Scripts\\activate")
        print("   Linux/Mac: source venv/bin/activate")
        return
    
    print(" Virtual environment detected")
    
    # Start FastAPI in a separate thread
    fastapi_thread = threading.Thread(target=run_fastapi, daemon=True)
    fastapi_thread.start()
    
    # Wait a moment for FastAPI to start
    time.sleep(2)
    
    # Start Streamlit
    try:
        run_streamlit()
    except KeyboardInterrupt:
        print("\n Shutting down FarmLLM...")
        print("Thank you for using FarmLLM!")

if __name__ == "__main__":
    main()
