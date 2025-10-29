#!/usr/bin/env python3
"""
Setup script for FarmLLM - Agricultural RAG System
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"{description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"{description} failed: {e.stderr}")
        return False

def create_env_file():
    """Create .env file from template"""
    env_file = Path(".env")
    if not env_file.exists():
        print("Creating .env file...")
        with open(".env", "w") as f:
            f.write("""# OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

# Weather API Key (OpenWeatherMap)
WEATHER_API_KEY=your_weather_api_key_here

# Database Configuration
CHROMA_PERSIST_DIRECTORY=./chroma_db

# Application Configuration
DEBUG=True
HOST=0.0.0.0
PORT=8000
""")
        print(".env file created. Please update with your API keys.")
    else:
        print(".env file already exists")

def main():
    """Main setup function"""
    print("🌾 Setting up FarmLLM - Agricultural RAG System")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"Python {sys.version.split()[0]} detected")
    
    # Create virtual environment
    if not Path("venv").exists():
        if not run_command("python -m venv venv", "Creating virtual environment"):
            sys.exit(1)
    
    # Determine activation script based on OS
    if os.name == 'nt':  # Windows
        activate_script = "venv\\Scripts\\activate"
        pip_command = "venv\\Scripts\\pip"
    else:  # Unix/Linux/MacOS
        activate_script = "source venv/bin/activate"
        pip_command = "venv/bin/pip"
    
    # Install requirements
    if not run_command(f"{pip_command} install -r requirements.txt", "Installing Python packages"):
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Create necessary directories
    directories = ["chroma_db", "logs", "data"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"Created directory: {directory}")
    
    print("\nSetup completed successfully!")
    print("\nNext steps:")
    print("1. Update .env file with your API keys:")
    print("   - Get OpenAI API key from: https://platform.openai.com/api-keys")
    print("   - Get Weather API key from: https://openweathermap.org/api")
    print("2. Activate virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("3. Start the FastAPI server:")
    print("   python main.py")
    print("4. Start the Streamlit interface (in another terminal):")
    print("   streamlit run streamlit_app.py")
    print("\nAccess the application at:")
    print("   - API: http://localhost:8000")
    print("   - Web Interface: http://localhost:8501")
    print("   - API Documentation: http://localhost:8000/docs")

if __name__ == "__main__":
    main()
