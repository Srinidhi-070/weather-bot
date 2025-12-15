#!/usr/bin/env python3
"""
Simple script to run the backend server
"""
import uvicorn
import sys
import os

# Add backend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

if __name__ == "__main__":
    # Change to backend directory
    os.chdir(os.path.join(os.path.dirname(__file__), 'backend'))
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)