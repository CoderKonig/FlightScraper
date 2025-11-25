# Flight Search API Options for Your Website

## Summary

Since Frontier's GoWild API is now protected with 403 errors, here are your best alternatives:

✅ **Virgin Atlantic Award Flights**: Seats.aero API
✅ **Frontier Regular Flights**: Duffel API or other flight search APIs

---

## 1. Virgin Atlantic Award Flights - Seats.aero API

### Overview
- **API**: Seats.aero Partner API
- **Coverage**: Virgin Atlantic Flying Club + 19 other loyalty programs
- **Best for**: Award flight availability searches

### Pricing
- **Pro Membership**: $9.99/month
- **API Calls**: 1,000 free per day (non-commercial use)
- **Overage**: Contact for commercial pricing

### Quick Start
1. Sign up: https://seats.aero
2. Get API key: https://seats.aero/apikey
3. Docs: https://developers.seats.aero

### API Basics
```bash
# Authentication Header
Partner-Authorization: your-api-key

# Base URL
https://seats.aero/partnerapi

# Example: Search Virgin Atlantic from ATL
curl -X GET "https://seats.aero/partnerapi/availability?program=VS&origin=ATL" \
  -H "Partner-Authorization: your-api-key"
```

### Python Example
```python
import requests

def search_virgin_atlantic_awards(api_key, origin, destination=None):
    """Search Virgin Atlantic award availability"""
    headers = {
        "Partner-Authorization": api_key,
        "Content-Type": "application/json"
    }

    params = {
        "program": "VS",  # Virgin Atlantic
        "origin": origin
    }

    if destination:
        params["destination"] = destination

    response = requests.get(
        "https://seats.aero/partnerapi/availability",
        headers=headers,
        params=params
    )

    return response.json()
```

---

## 2. Frontier Regular Flights - Multiple API Options

### Option A: Duffel API (Recommended)

**Coverage**: 300+ airlines including Frontier
**Pricing**: Pay-per-booking model with free searches
**Free Tier**: 1,500 free searches per order (e.g., 10 orders = 15,000 free searches)
**Overage**: $0.005 per search beyond free tier

#### Pricing Example
- Make 10 bookings → Get 15,000 free searches
- Use 25,000 searches → Pay (25,000 - 15,000) × $0.005 = $50

#### Quick Start
1. Sign up: https://app.duffel.com/join
2. Instant sandbox access
3. Docs: https://duffel.com/docs

#### API Basics
```bash
# Authentication
Duffel-Version: v1
Authorization: Bearer your_access_token

# Search Flights
POST https://api.duffel.com/air/offer_requests
Content-Type: application/json

{
  "data": {
    "slices": [
      {
        "origin": "ATL",
        "destination": "MIA",
        "departure_date": "2025-12-01"
      }
    ],
    "passengers": [
      {
        "type": "adult"
      }
    ],
    "cabin_class": "economy"
  }
}
```

#### Python Example
```python
import requests

def search_frontier_flights(access_token, origin, destination, date):
    """Search Frontier flights via Duffel API"""
    headers = {
        "Duffel-Version": "v1",
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    payload = {
        "data": {
            "slices": [{
                "origin": origin,
                "destination": destination,
                "departure_date": date
            }],
            "passengers": [{"type": "adult"}],
            "cabin_class": "economy"
        }
    }

    response = requests.post(
        "https://api.duffel.com/air/offer_requests",
        headers=headers,
        json=payload
    )

    return response.json()
```

### Option B: Aviationstack (Free Tier Available)

**Free Plan**: 100 API requests/month
**Paid Plans**: Starting at $49.99/month
**Coverage**: Flight status, schedules, routes
**Website**: https://aviationstack.com

**Good for**: Basic flight tracking, not comprehensive booking

### Option C: FlightAPI.io

**Pricing**: Free testing, then pay-per-use
**Coverage**: 700+ airlines including Frontier
**Website**: https://www.flightapi.io

---

## 3. Recommended Architecture for Your Website

### Backend Structure (Flask)
```
backend/
├── app.py                      # Main Flask app
├── apis/
│   ├── seats_aero.py          # Virgin Atlantic API wrapper
│   └── duffel.py              # Frontier flights API wrapper
├── routes/
│   ├── virgin_atlantic.py     # Virgin Atlantic endpoints
│   └── frontier.py            # Frontier endpoints
└── .env                       # API keys (never commit!)
```

### Flask Endpoints

```python
# backend/app.py
from flask import Flask, request, jsonify
from apis.seats_aero import search_virgin_atlantic_awards
from apis.duffel import search_frontier_flights

app = Flask(__name__)

@app.route('/api/virgin-atlantic/search', methods=['POST'])
def search_virgin_atlantic():
    """Search Virgin Atlantic award flights"""
    data = request.json
    results = search_virgin_atlantic_awards(
        origin=data['origin'],
        destination=data.get('destination'),
        date=data.get('date')
    )
    return jsonify(results)

@app.route('/api/frontier/search', methods=['POST'])
def search_frontier():
    """Search Frontier regular flights"""
    data = request.json
    results = search_frontier_flights(
        origin=data['origin'],
        destination=data['destination'],
        date=data['date']
    )
    return jsonify(results)
```

### Frontend (React)
```javascript
// Search Virgin Atlantic Awards
const searchVirginAtlantic = async (origin, destination, date) => {
  const response = await fetch('http://localhost:5000/api/virgin-atlantic/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ origin, destination, date })
  });
  return response.json();
};

// Search Frontier Flights
const searchFrontier = async (origin, destination, date) => {
  const response = await fetch('http://localhost:5000/api/frontier/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ origin, destination, date })
  });
  return response.json();
};
```

---

## 4. Cost Analysis

### Scenario: 1,000 searches per month

**Virgin Atlantic (Seats.aero)**:
- 1,000 searches/month = Free (under daily limit)
- Cost: $9.99/month (Pro subscription)

**Frontier (Duffel)**:
- If you make 1 booking/month: 1,500 free searches
- 1,000 searches = Free
- Cost: $0 (usage-based)

**Total Monthly Cost**: ~$10/month for both APIs

---

## 5. Next Steps

### Immediate Actions
1. ✅ Sign up for Seats.aero Pro ($9.99/month)
2. ✅ Sign up for Duffel (free sandbox)
3. ✅ Get API keys from both services
4. ✅ Test APIs with Postman or curl
5. ✅ Integrate into your Flask backend

### Implementation Order
1. **Week 1**: Set up Seats.aero for Virgin Atlantic
   - Create API wrapper
   - Add Flask endpoint
   - Test with frontend

2. **Week 2**: Set up Duffel for Frontier
   - Create API wrapper
   - Add Flask endpoint
   - Test with frontend

3. **Week 3**: Polish & Deploy
   - Error handling
   - Rate limiting
   - Caching
   - Deploy to production

---

## 6. Resources

### Virgin Atlantic (Seats.aero)
- [Seats.aero Developer Hub](https://developers.seats.aero/)
- [Getting Started](https://developers.seats.aero/reference/getting-started-p)
- [Bulk Availability API](https://developers.seats.aero/reference/get-availability)
- [Knowledge Base](https://docs.seats.aero/article/68-do-you-have-an-api)

### Frontier (Duffel)
- [Duffel Homepage](https://duffel.com/)
- [Pricing](https://duffel.com/pricing)
- [Frontier Airlines Integration](https://duffel.com/flights/airlines/frontier-airlines)
- [Searching for Flights - Postman](https://www.postman.com/duffelhq/duffel/request/d2uf4uu/searching-for-flights)

### Alternative APIs
- [Aviationstack](https://aviationstack.com/) - 100 free requests/month
- [FlightAPI.io](https://www.flightapi.io/) - 700+ airlines
- [AirLabs](https://airlabs.co/frontier-airlines-developer-api) - Flight tracking

---

## 7. Summary

| Feature | Virgin Atlantic | Frontier |
|---------|----------------|----------|
| **API Provider** | Seats.aero | Duffel |
| **Monthly Cost** | $9.99 | Free (usage-based) |
| **Free Calls** | 1,000/day | 1,500 per booking |
| **Best For** | Award availability | Regular flight prices |
| **Coverage** | 20 loyalty programs | 300+ airlines |
| **Sign Up** | seats.aero | duffel.com |

**Total Cost**: ~$10/month for comprehensive flight search across both airlines!
