import requests
import time
import subprocess
import sys
import os

def test_api():
    # Start the server
    process = subprocess.Popen([sys.executable, "main.py"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print("Server started with PID:", process.pid)
    
    # Wait for server to start
    time.sleep(3)
    
    try:
        # Test the endpoint
        user_id = "test_user_123"
        url = f"http://127.0.0.1:8000/dailyaffirmation/{user_id}"
        print(f"Testing URL: {url}")
        
        response = requests.get(url)
        print("Status Code:", response.status_code)
        print("Response JSON:", response.json())
        
        assert response.status_code == 200
        data = response.json()
        assert data["user_id"] == user_id
        assert "affirmation" in data
        assert isinstance(data["affirmation"], str)
        assert len(data["affirmation"]) > 0
        
        print("Test PASSED!")
        
    except Exception as e:
        print("Test FAILED:", e)
        # Print server output if failed
        stdout, stderr = process.communicate(timeout=1)
        print("Server STDOUT:", stdout.decode())
        print("Server STDERR:", stderr.decode())
        
    finally:
        # Kill the server
        process.terminate()
        process.wait()
        print("Server stopped.")

if __name__ == "__main__":
    test_api()
