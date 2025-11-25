# Flight Checker

A web app to find the best Frontier flights using your Go Fly Pass, with support for Virgin Atlantic points checking.

## Project Structure

```
Flight Checker/
├── backend/          # Python Flask API + Selenium scraper
│   ├── app.py        # Flask API server
│   ├── scraper.py    # Frontier flight scraper
│   └── requirements.txt
└── frontend/         # React web app
    └── src/
        ├── App.jsx   # Main UI component
        └── App.css   # Styling
```

## Setup Instructions

### Backend (Python)

1. Navigate to the backend folder:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run the Flask server:
   ```bash
   python app.py
   ```

The backend will run on `http://localhost:5000`

### Testing the Scraper (Optional but Recommended)

Before running the full web app, test the scraper independently:

1. With the backend virtual environment activated:
   ```bash
   cd backend
   python test_scraper.py
   ```

2. This will:
   - Open a visible Chrome browser so you can watch what's happening
   - Search for flights from DEN to LAX (7 days from now)
   - Take screenshots at each step for debugging
   - Save the HTML source if results aren't found

3. Debug files created:
   - `debug_initial.png` - Screenshot of Frontier homepage
   - `debug_results.png` - Screenshot of results page
   - `debug_page.html` - Full HTML source for inspection

4. If the scraper doesn't work perfectly on first try:
   - Check the screenshots to see where it fails
   - Look at `debug_page.html` to find the correct CSS selectors
   - Update `scraper.py` with the correct selectors for your needs

### Frontend (React)

1. Navigate to the frontend folder:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

The frontend will run on `http://localhost:5173`

## Usage

1. Start both the backend and frontend servers
2. Open the web app in your browser
3. Enter origin and destination airport codes (e.g., DEN, LAX)
4. Select your travel dates
5. Click "Search Flights" to see available options

## How the Scraper Works

The scraper uses Selenium (browser automation) to:
1. Navigate to Frontier's website
2. Fill in the flight search form (origin, destination, date)
3. Click search and wait for results
4. Extract flight information from the results page

**Important Notes:**
- The scraper tries multiple CSS selectors to find form elements
- It takes screenshots and saves HTML for debugging
- If Frontier's website changes, you may need to update the selectors in `scraper.py`
- Web scraping can be fragile - it may break if the website updates

## Debugging Tips

If flights aren't showing up:

1. Run `test_scraper.py` and watch the browser to see where it fails
2. Check `debug_initial.png` - did it load the homepage correctly?
3. Check `debug_results.png` - did it reach the results page?
4. Look at `debug_page.html` and search for flight information
5. Update the CSS selectors in `extract_flight_results()` in `scraper.py`

Common issues:
- **Bot detection**: Frontier might block automated browsers
- **Slow loading**: Increase `time.sleep()` values if pages load slowly
- **Changed layout**: Website updates require selector updates
- **CAPTCHA**: May need to handle CAPTCHA challenges

## Next Steps

- [ ] Refine scraper selectors after testing with real Frontier searches
- [ ] Add authentication for your Frontier Go Fly Pass account
- [ ] Handle edge cases (no flights available, errors, etc.)
- [ ] Integrate Virgin Atlantic points checking (pointsyeah.com or Seats.aero)
- [ ] Add filtering and sorting options for flight results
- [ ] Add support for flexible date searches (show cheapest days in a range)
- [ ] Implement caching to avoid repeated scraping
