#!/usr/bin/env python3
"""
Enhanced UI startup script for FarmLLM
"""

import subprocess
import sys
import time
import webbrowser
from pathlib import Path

def main():
    """Start the enhanced FarmLLM UI"""
    print("🌾 Starting FarmLLM - Enhanced Agricultural Assistant")
    print("=" * 60)
    
    # Check if API server is running
    try:
        import requests
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            print("✅ API server is running")
        else:
            print("⚠️ API server not responding properly")
    except:
        print("❌ API server not running. Please start it first:")
        print("   python main.py")
        return
    
    print("🚀 Starting enhanced Streamlit interface...")
    print("🌐 The interface will open at: http://localhost:8501")
    print("📖 API documentation: http://localhost:8000/docs")
    print("\n" + "=" * 60)
    
    # Start Streamlit
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
    except KeyboardInterrupt:
        print("\n👋 Shutting down FarmLLM...")
        print("Thank you for using FarmLLM!")

if __name__ == "__main__":
    main()
