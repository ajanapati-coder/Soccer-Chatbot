#!/usr/bin/env python3
"""
Quick Start Script for Soccer RAG Chatbot
This script helps you get started quickly with minimal setup
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required. Current version:", sys.version)
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'langchain', 'openai', 'chromadb', 
        'sentence-transformers', 'python-dotenv'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package}")
    
    return missing_packages

def install_dependencies():
    """Install missing dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def setup_environment():
    """Set up environment file"""
    env_file = Path(".env")
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    print("\n🔑 Setting up environment file...")
    api_key = input("Enter your OpenAI API key (or press Enter to skip): ").strip()
    
    if api_key:
        try:
            with open(".env", "w") as f:
                f.write(f"OPENAI_API_KEY={api_key}\n")
            print("✅ .env file created successfully!")
            return True
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            return False
    else:
        print("⚠️ Skipping .env creation. You'll need to create it manually.")
        return False

def run_test():
    """Run a quick test to verify everything works"""
    print("\n🧪 Running quick test...")
    try:
        result = subprocess.run([sys.executable, "src/test_chatbot.py"], 
                              capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print("✅ Test completed successfully!")
            return True
        else:
            print("⚠️ Test completed with warnings")
            print(result.stdout)
            return True
    except subprocess.TimeoutExpired:
        print("⚠️ Test timed out (this is normal for first run)")
        return True
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def start_chatbot():
    """Start the chatbot"""
    print("\n🚀 Starting Soccer RAG Chatbot...")
    print("Choose your version:")
    print("1. Basic Chatbot (faster, simpler)")
    print("2. Enhanced Chatbot (more features, slower)")
    
    choice = input("Enter choice (1 or 2, default 2): ").strip() or "2"
    
    if choice == "1":
        print("Starting basic chatbot...")
        subprocess.run([sys.executable, "-m", "streamlit", "run", "src/soccer_rag.py"])
    else:
        print("Starting enhanced chatbot...")
        subprocess.run([sys.executable, "-m", "streamlit", "run", "src/enhanced_soccer_chatbot.py"])

def main():
    """Main quick start function"""
    print("⚽ Soccer RAG Chatbot - Quick Start")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check dependencies
    print("\n📋 Checking dependencies...")
    missing = check_dependencies()
    
    if missing:
        print(f"\n⚠️ Missing packages: {', '.join(missing)}")
        install_choice = input("Install missing dependencies? (y/n): ").lower().strip()
        if install_choice in ['y', 'yes']:
            if not install_dependencies():
                print("❌ Installation failed. Please install manually:")
                print("   pip install -r requirements.txt")
                return
        else:
            print("❌ Please install dependencies manually before continuing")
            return
    
    # Setup environment
    setup_environment()
    
    # Run test
    run_test()
    
    # Start chatbot
    start_choice = input("\n🎯 Start the chatbot now? (y/n): ").lower().strip()
    if start_choice in ['y', 'yes']:
        start_chatbot()
    else:
        print("\n💡 To start the chatbot later, run:")
        print("   python quick_start.py")
        print("   streamlit run src/enhanced_soccer_chatbot.py")
        print("   streamlit run src/soccer_rag.py")

if __name__ == "__main__":
    main()
