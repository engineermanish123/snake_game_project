#!/usr/bin/env python3
"""
Snake Game Launcher
AI Coding Challenge - Complete Snake Game Implementation

This script sets up and runs the complete Snake Game with:
- Backend API with database storage
- Frontend with modern UI
- Player statistics and leaderboard
- Multiple difficulty levels
- Real-time score tracking

Usage:
    python run_game.py

Then open http://localhost:8000 in your browser
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version}")

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Packages installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        sys.exit(1)

def check_backend_file():
    """Check if backend file exists"""
    backend_file = Path("backend/app.py")
    if not backend_file.exists():
        print(f"❌ Error: Backend file not found: {backend_file}")
        sys.exit(1)
    print(f"✅ Backend file found: {backend_file}")

def create_directories():
    """Create necessary directories"""
    os.makedirs("backend", exist_ok=True)
    print("✅ Directories created/verified")

def start_server():
    """Start the FastAPI server"""
    print("🚀 Starting Snake Game Server...")
    print("📁 Database will be created in: backend/game_data.json")
    print("🌐 Server will be available at: http://localhost:8000")
    print("🎮 Game will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("\n" + "="*50)
    print("🎮 SNAKE GAME - AI CODING CHALLENGE")
    print("="*50)
    print("\nGame Features:")
    print("• Modern UI with gradient design")
    print("• Player name registration")
    print("• Real-time score tracking")
    print("• Leaderboard system")
    print("• Multiple difficulty levels")
    print("• Player statistics")
    print("• Persistent data storage")
    print("• Game over animations")
    print("\nControls:")
    print("• Arrow Keys or WASD to move")
    print("• Start/Pause/Restart buttons")
    print("\n" + "="*50)
    print("Starting server... (Press Ctrl+C to stop)")
    print("="*50 + "\n")
    
    try:
        # Change to backend directory and run the app
        os.chdir("backend")
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Game server stopped. Thanks for playing!")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

def main():
    """Main function"""
    print("🐍 Snake Game - AI Coding Challenge Setup")
    print("=" * 50)
    
    # Change to project directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Run checks and setup
    check_python_version()
    create_directories()
    check_backend_file()
    install_requirements()
    
    # Start the server
    start_server()

if __name__ == "__main__":
    main()
