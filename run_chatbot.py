#!/usr/bin/env python3
"""
Simple launcher for the Soccer RAG Chatbot
"""

import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def main():
    print("⚽ Starting Soccer RAG Chatbot...")
    print("Choose your chatbot version:")
    print("1. Basic Soccer Chatbot")
    print("2. Enhanced Soccer Chatbot (Recommended)")
    
    choice = input("Enter your choice (1 or 2): ").strip()
    
    if choice == "1":
        print("Starting basic chatbot...")
        from src.soccer_rag import main as basic_main
        basic_main()
    elif choice == "2":
        print("Starting enhanced chatbot...")
        from src.enhanced_soccer_chatbot import main as enhanced_main
        enhanced_main()
    else:
        print("Invalid choice. Starting enhanced chatbot by default...")
        from src.enhanced_soccer_chatbot import main as enhanced_main
        enhanced_main()

if __name__ == "__main__":
    main()
