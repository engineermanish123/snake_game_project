#!/usr/bin/env python3
"""
Test script for Snake Game API
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_api():
    print("🧪 Testing Snake Game API...")
    
    # Test 1: Get game stats
    print("\n1. Testing game stats...")
    try:
        response = requests.get(f"{BASE_URL}/stats")
        print(f"✅ Stats: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    # Test 2: Save a score
    print("\n2. Testing save score...")
    try:
        score_data = {
            "player_name": "TestPlayer",
            "score": 150,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        response = requests.post(f"{BASE_URL}/save-score", json=score_data)
        print(f"✅ Save score: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    # Test 3: Get leaderboard
    print("\n3. Testing leaderboard...")
    try:
        response = requests.get(f"{BASE_URL}/leaderboard")
        print(f"✅ Leaderboard: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    # Test 4: Get player stats
    print("\n4. Testing player stats...")
    try:
        response = requests.get(f"{BASE_URL}/player/TestPlayer")
        print(f"✅ Player stats: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    # Test 5: Save another score
    print("\n5. Testing second score...")
    try:
        score_data = {
            "player_name": "Alice",
            "score": 200,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        response = requests.post(f"{BASE_URL}/save-score", json=score_data)
        print(f"✅ Save second score: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    # Test 6: Get updated leaderboard
    print("\n6. Testing updated leaderboard...")
    try:
        response = requests.get(f"{BASE_URL}/leaderboard")
        print(f"✅ Updated leaderboard: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    print("\n🎉 All API tests passed!")
    return True

if __name__ == "__main__":
    test_api()
