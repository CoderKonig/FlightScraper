# Virgin Atlantic Award Flight Search - Seats.aero API Integration

## Overview

Since PointsYeah doesn't offer a public API, **Seats.aero** is your best option for programmatically searching Virgin Atlantic Flying Club award availability.

## Seats.aero API Details

### Pricing & Access
- **Pro Membership**: $9.99/month
- **API Calls**: 1,000 free calls per day (non-commercial)
- **Commercial Use**: Requires written agreement with Seats.aero

### Sign Up & Get API Key
1. Sign up for Seats.aero Pro: https://seats.aero
2. Generate API key: https://seats.aero/apikey
3. View developer docs: https://developers.seats.aero

## API Basics

### Authentication
Include your API key in the `Partner-Authorization` header:

```bash
Partner-Authorization: your-api-key-here
```

### Base URL
```
https://seats.aero/partnerapi
```

### Format
- All requests/responses use JSON
- GET requests use query parameters
- POST requests require `Content-Type: application/json`

## Available Endpoints

### 1. Bulk Availability
**Endpoint**: `GET https://seats.aero/partnerapi/availability`

Retrieve multiple availability results from a specific mileage program.

**Use case**: Broad searches across regions (e.g., all Virgin Atlantic flights from ATL)

**Example Request**:
```bash
curl -X GET "https://seats.aero/partnerapi/availability?program=VS&origin=ATL" \
  -H "Partner-Authorization: your-api-key"
```

### 2. Cached Search
**Use case**: Specific airports and dates

**When to use**: When you have specific origin, destination, and travel dates in mind

### 3. Live Search
**Status**: ⚠️ Requires commercial agreement
**Use case**: Real-time availability searches

## Virgin Atlantic Program Code
Use program code: **VS** for Virgin Atlantic Flying Club

## Example Integration with Your App

### Python Example
```python
import requests

class SeatsAeroAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://seats.aero/partnerapi"
        self.headers = {
            "Partner-Authorization": api_key,
            "Content-Type": "application/json"
        }

    def search_virgin_atlantic(self, origin, destination=None, date=None):
        """
        Search for Virgin Atlantic award availability

        Args:
            origin: Origin airport code (e.g., 'ATL')
            destination: Destination code (optional)
            date: Travel date (optional)
        """
        params = {
            "program": "VS",  # Virgin Atlantic
            "origin": origin
        }

        if destination:
            params["destination"] = destination

        if date:
            params["date"] = date

        url = f"{self.base_url}/availability"
        response = requests.get(url, headers=self.headers, params=params)

        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"API error: {response.status_code} - {response.text}")

# Usage
api = SeatsAeroAPI("your-api-key-here")
flights = api.search_virgin_atlantic("ATL", "LHR", "2025-12-15")
print(flights)
```

## Next Steps

1. **Sign up for Seats.aero Pro** ($9.99/month)
2. **Generate your API key** at https://seats.aero/apikey
3. **Test the API** with the Bulk Availability endpoint
4. **Integrate into your Flask backend**
5. **Add Virgin Atlantic search to your frontend UI**

## Rate Limits
- **Pro Users**: 1,000 calls/day (free)
- **Commercial**: Contact developers@seats.aero

## Support
- Developer Portal: https://developers.seats.aero
- Commercial Inquiries: developers@seats.aero
- Knowledge Base: https://docs.seats.aero

## Resources
- [Seats.aero Developer Hub](https://developers.seats.aero/)
- [Getting Started Guide](https://developers.seats.aero/reference/getting-started-p)
- [Bulk Availability API](https://developers.seats.aero/reference/get-availability)
- [Do you have an API? - Knowledge Base](https://docs.seats.aero/article/68-do-you-have-an-api)
