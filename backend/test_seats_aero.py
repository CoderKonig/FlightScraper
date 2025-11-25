"""
Test script for Seats.aero API
Use your premium account API key to search Virgin Atlantic flights
"""
import requests
import json
from datetime import datetime, timedelta

class SeatsAeroAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://seats.aero/partnerapi"
        self.headers = {
            "Partner-Authorization": api_key,
            "Content-Type": "application/json"
        }

    def test_connection(self):
        """Test if API key is valid"""
        print("=" * 60)
        print("Testing Seats.aero API Connection")
        print("=" * 60)

        # Try a simple availability query
        params = {
            "program": "VS",  # Virgin Atlantic
            "origin": "ATL"
        }

        try:
            response = requests.get(
                f"{self.base_url}/availability",
                headers=self.headers,
                params=params,
                timeout=30
            )

            print(f"\nStatus Code: {response.status_code}")

            if response.status_code == 200:
                print("[SUCCESS] API key is valid!")
                data = response.json()
                print(f"\nResponse structure:")
                print(f"  Type: {type(data)}")

                if isinstance(data, list):
                    print(f"  Results count: {len(data)}")
                    if len(data) > 0:
                        print(f"\n  First result sample:")
                        print(f"  {json.dumps(data[0], indent=2)[:500]}...")
                elif isinstance(data, dict):
                    print(f"  Keys: {list(data.keys())}")

                return True

            elif response.status_code == 401:
                print("[ERROR] Invalid API key (401 Unauthorized)")
                print("  Make sure you copied the full API key from seats.aero/apikey")
                return False

            elif response.status_code == 403:
                print("[ERROR] Access forbidden (403)")
                print("  Your premium account may not have API access enabled")
                return False

            elif response.status_code == 429:
                print("[ERROR] Rate limit exceeded (429)")
                print("  You may have exceeded 1,000 calls today")
                return False

            else:
                print(f"[ERROR] Unexpected status: {response.status_code}")
                print(f"Response: {response.text[:200]}")
                return False

        except requests.exceptions.Timeout:
            print("[ERROR] Request timed out after 30 seconds")
            return False
        except Exception as e:
            print(f"[ERROR] Request failed: {str(e)}")
            return False

    def search_virgin_atlantic(self, origin, destination=None, date=None):
        """
        Search Virgin Atlantic award flights

        Args:
            origin: Origin airport code (e.g., 'ATL')
            destination: Destination airport code (optional)
            date: Date string 'YYYY-MM-DD' (optional)
        """
        print("\n" + "=" * 60)
        print(f"Searching Virgin Atlantic from {origin}")
        if destination:
            print(f"  to {destination}")
        if date:
            print(f"  on {date}")
        print("=" * 60)

        params = {
            "program": "VS",
            "origin": origin
        }

        if destination:
            params["destination"] = destination

        if date:
            params["date"] = date

        try:
            response = requests.get(
                f"{self.base_url}/availability",
                headers=self.headers,
                params=params,
                timeout=30
            )

            print(f"\nStatus: {response.status_code}")

            if response.status_code == 200:
                data = response.json()

                if isinstance(data, list) and len(data) > 0:
                    print(f"\n[SUCCESS] Found {len(data)} results!")

                    # Display first few results
                    for i, result in enumerate(data[:3], 1):
                        print(f"\n--- Result {i} ---")
                        print(json.dumps(result, indent=2))

                    if len(data) > 3:
                        print(f"\n... and {len(data) - 3} more results")

                    return data
                else:
                    print("\n[INFO] No flights found for this search")
                    return []

            else:
                print(f"[ERROR] Search failed: {response.status_code}")
                print(response.text[:200])
                return None

        except Exception as e:
            print(f"[ERROR] Search failed: {str(e)}")
            return None

def main():
    print("Seats.aero API Test - Virgin Atlantic Award Flights")
    print("=" * 60)

    # REPLACE THIS with your actual API key from seats.aero/apikey
    API_KEY = "your-api-key-here"

    if API_KEY == "your-api-key-here":
        print("\n[SETUP REQUIRED]")
        print("1. Go to: https://seats.aero/apikey")
        print("2. Copy your API key")
        print("3. Edit this file and replace 'your-api-key-here' with your actual key")
        print("4. Run this script again")
        return

    # Initialize API
    api = SeatsAeroAPI(API_KEY)

    # Test 1: Check if API key works
    if not api.test_connection():
        print("\n[FAILED] Could not connect to Seats.aero API")
        print("Check your API key and try again")
        return

    # Test 2: Search Virgin Atlantic from ATL (broad search)
    print("\n" + "=" * 60)
    print("Test 2: Broad Search (ATL to anywhere)")
    print("=" * 60)
    api.search_virgin_atlantic("ATL")

    # Test 3: Search specific route
    print("\n" + "=" * 60)
    print("Test 3: Specific Route (ATL to LHR)")
    print("=" * 60)
    api.search_virgin_atlantic("ATL", "LHR")

    # Test 4: Search with specific date
    tomorrow = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')
    print("\n" + "=" * 60)
    print(f"Test 4: Specific Date ({tomorrow})")
    print("=" * 60)
    api.search_virgin_atlantic("ATL", "LHR", tomorrow)

    print("\n" + "=" * 60)
    print("Testing Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Review the API response structure above")
    print("2. Integrate into your Flask backend (backend/app.py)")
    print("3. Add frontend UI to search Virgin Atlantic flights")

if __name__ == "__main__":
    main()
