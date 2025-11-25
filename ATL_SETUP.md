# Flight Checker - ATL Setup Guide

Your ATL-optimized Frontier Go Wild flight checker using the API-based scraper!

## 🎯 What We Built

- **API-based scraper**: No browser, no CAPTCHA - directly queries Frontier's booking API
- **ATL-optimized**: Defaults to Atlanta as origin airport
- **Flask backend**: RESTful API with multiple search modes
- **React frontend**: Clean UI for searching flights

## 📁 Project Structure

```
Flight Checker/
├── backend/
│   ├── app.py                 # Flask API server (ATL-optimized)
│   ├── frontier_api.py        # API scraper wrapper
│   ├── gowild_scraper.py      # Original scraper script
│   ├── test_api.py            # Test script
│   └── requirements.txt       # Python dependencies
└── frontend/
    └── src/
        ├── App.jsx            # React UI
        └── App.css            # Styling
```

## 🚧 Current Challenge: Frontier API Protection

**Issue**: Frontier added 403 Forbidden protection to their booking API
**Why**: Prevents unauthorized automated access

### Solution: Use Browser Cookies

The scraper needs to authenticate by using your logged-in Chrome session:

#### Step-by-Step:

1. **Close Chrome completely** (important - browsercookie can't access locked files)

2. **Log into Frontier** in a new Chrome session:
   - Go to https://www.flyfrontier.com
   - Log in with your Go Wild Pass account

3. **Close Chrome again**

4. **Run the scraper with cookies**:
   ```bash
   cd backend
   venv\Scripts\activate
   python gowild_scraper.py -o ATL -d 7 -c
   ```

   Flags:
   - `-o ATL` - Origin airport (Atlanta)
   - `-d 7` - Search 7 days from today
   - `-c` - Use Chrome cookies for authentication

## 🎮 Usage Examples

### Command Line (Original Script)

```bash
# Search ATL to all destinations, tomorrow
python gowild_scraper.py -o ATL -d 1 -c

# Search ATL to all destinations, 7 days from now
python gowild_scraper.py -o ATL -d 7 -c

# Search with round-trip option
python gowild_scraper.py -o ATL -d 7 -c -t 1
```

### API Endpoints (Once Cookies Work)

**1. Search specific route from ATL:**
```bash
POST http://localhost:5000/api/search-flights
{
  "origin": "ATL",
  "destination": "MIA",
  "startDate": "2025-12-02"
}
```

**2. Search all destinations from ATL:**
```bash
POST http://localhost:5000/api/search-from-atl
{
  "startDate": "2025-12-02",
  "maxDestinations": 10
}
```

**3. Search date range:**
```bash
POST http://localhost:5000/api/search-date-range
{
  "destination": "LAX",
  "startDate": "2025-12-02",
  "days": 7
}
```

**4. Get all destinations:**
```bash
GET http://localhost:5000/api/destinations
```

## 🔧 Setup Instructions

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Frontend

```bash
cd frontend
npm install
```

### Run the App

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

## 🎯 ATL-Specific Features

1. **Default Origin**: All searches default to ATL
2. **Quick Searches**: Optimized endpoints for common ATL routes
3. **Popular Destinations**: Pre-configured with all Frontier destinations from ATL

### Popular Routes from ATL

- **Florida**: Miami (MIA), Orlando (MCO), Tampa (TPA), Fort Lauderdale (FLL)
- **Caribbean**: Cancun (CUN), Punta Cana (PUJ), San Juan (SJU)
- **Major Cities**: Las Vegas (LAS), Denver (DEN), Chicago (ORD/MDW)

## 🐛 Troubleshooting

### "403 Forbidden" Error
- **Cause**: Not authenticated with Frontier
- **Fix**: Close Chrome, log into Frontier, close Chrome, run with `-c` flag

### "Permission denied: Cookies"
- **Cause**: Chrome is running and has cookies file locked
- **Fix**: Close Chrome completely (check Task Manager)

### "No flights found"
- Check if Go Wild Pass flights are available for that route/date
- Try a different date or destination
- Verify you're logged into Frontier

## 📚 API Response Format

```json
{
  "origin": "ATL",
  "destination": "MIA",
  "date": "2025-12-02",
  "flights": [
    {
      "origin": "ATL",
      "destination": "MIA",
      "destination_name": "Miami, FL",
      "date": "2025-12-02",
      "departure_time": "10:30 AM",
      "arrival_time": "1:45 PM",
      "duration": "2h 15m",
      "stops": "Nonstop",
      "price": 19.99,
      "seats_remaining": 5
    }
  ],
  "count": 1
}
```

## 🚀 Next Steps

1. **Test the cookie authentication** - Follow steps above
2. **Update frontend** - Once backend works, connect React app
3. **Add Virgin Atlantic integration** - Use Seats.aero or pointsyeah.com APIs
4. **Add filtering** - Sort by price, duration, stops
5. **Add alerts** - Email notifications for price drops

## 📝 Notes

- The scraper is respectful with delays between requests
- Searches may take time when checking many destinations
- Go Wild seats are limited and sell out fast
- Prices shown are Go Wild Pass prices only

## 🔗 Resources

- [Frontier Airlines](https://www.flyfrontier.com)
- [Go Wild Pass Info](https://www.flyfrontier.com/gowild)
- [Seats.aero](https://seats.aero) - For award flight searches
- [PointsYeah](https://pointsyeah.com) - Points valuation

---

Happy flying from ATL! ✈️
