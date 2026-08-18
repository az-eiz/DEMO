import json
import requests
from datetime import datetime
from pathlib import Path

def process_numbers(numbers):
    """Data processing and calculations"""
    if not numbers:
        return {}
    
    total = sum(numbers)
    avg = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    
    return {
        "sum": total,
        "average": round(avg, 2),
        "max": maximum,
        "min": minimum,
        "count": len(numbers)
    }

def fetch_api_data(api_url="https://jsonplaceholder.typicode.com/posts/1"):
    """Fetch data from API"""
    try:
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

def save_to_file(data, filename="output.json"):
    """File I/O: Save data to file"""
    filepath = Path(filename)
    try:
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"✓ Data saved to {filepath}")
        return True
    except IOError as e:
        print(f"✗ Error writing file: {e}")
        return False

def demo():
    print("hello!")
    print("\n" + "="*50)
    print("🚀 DEMO: Running all features")
    print("="*50)
    
    # Feature 1: Data Processing
    print("\n1️⃣  DATA PROCESSING")
    numbers = [10, 25, 15, 30, 5]
    stats = process_numbers(numbers)
    print(f"Input: {numbers}")
    print(f"📊 Statistics: {stats}")
    save_to_file({"stats": stats, "timestamp": datetime.now().isoformat()}, "stats.json")
    
    # Feature 2: API Integration
    print("\n2️⃣  API INTEGRATION")
    print("📡 Fetching from https://jsonplaceholder.typicode.com/posts/1...")
    api_data = fetch_api_data()
    print(f"✓ Got {len(api_data)} fields from API")
    print(f"   Title: {api_data.get('title', 'N/A')[:50]}")
    print(f"   Body: {api_data.get('body', 'N/A')[:60]}...")
    save_to_file({"api_response": api_data, "timestamp": datetime.now().isoformat()}, "api_data.json")
    
    # Feature 3: File I/O
    print("\n3️⃣  FILE I/O")
    sample_data = {
        "message": "Sample data from demo",
        "timestamp": datetime.now().isoformat(),
        "values": [1, 2, 3, 4, 5],
        "metadata": {"created_by": "demo", "version": "1.0"}
    }
    save_to_file(sample_data, "demo_output.json")
    
    print("\n" + "="*50)
    print("✅ All features executed successfully!")
    print("="*50)
    print("\n📁 Generated files:")
    for f in ["stats.json", "api_data.json", "demo_output.json"]:
        if Path(f).exists():
            size = Path(f).stat().st_size
            print(f"   ✓ {f} ({size} bytes)")

if __name__ == "__main__":
    demo()
