from flask import Flask, request, jsonify
from flask_cors import CORS
from frontier_api import search_specific_destination, search_from_atl, all_destinations
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

@app.route('/api/search-flights', methods=['POST'])
def search_flights():
    """Search for Go Wild flights between specific airports"""
    try:
        data = request.json
        origin = data.get('origin', 'ATL').upper()  # Default to ATL
        destination = data.get('destination', '').upper()
        start_date = data.get('startDate')

        if not destination or not start_date:
            return jsonify({'error': 'Missing destination or date'}), 400

        # Parse date
        try:
            date_obj = datetime.strptime(start_date, '%Y-%m-%d')
        except ValueError:
            return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400

        # Search flights
        flights = search_specific_destination(origin, destination, date_obj)

        return jsonify({
            'origin': origin,
            'destination': destination,
            'date': start_date,
            'flights': flights,
            'count': len(flights)
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search-from-atl', methods=['POST'])
def search_atl_flights():
    """Search all Go Wild flights from ATL on a specific date"""
    try:
        data = request.json
        start_date = data.get('startDate')
        max_destinations = data.get('maxDestinations')  # Optional limit

        if not start_date:
            return jsonify({'error': 'Missing start date'}), 400

        # Parse date
        try:
            date_obj = datetime.strptime(start_date, '%Y-%m-%d')
        except ValueError:
            return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400

        # Search all flights from ATL
        all_flights = search_from_atl(date_obj, max_destinations)

        # Format response
        formatted_flights = []
        for dest_code, dest_info in all_flights.items():
            for flight in dest_info['flights']:
                formatted_flights.append(flight)

        return jsonify({
            'origin': 'ATL',
            'date': start_date,
            'destinations_found': len(all_flights),
            'total_flights': len(formatted_flights),
            'flights': formatted_flights
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/destinations', methods=['GET'])
def get_destinations():
    """Get all available Frontier destinations"""
    return jsonify({
        'destinations': [
            {'code': code, 'name': name}
            for code, name in sorted(all_destinations.items(), key=lambda x: x[1])
        ]
    }), 200

@app.route('/api/search-date-range', methods=['POST'])
def search_date_range():
    """Search for cheapest flights from ATL within a date range"""
    try:
        data = request.json
        destination = data.get('destination', '').upper()
        start_date = data.get('startDate')
        days = data.get('days', 7)  # Search next 7 days by default

        if not start_date:
            return jsonify({'error': 'Missing start date'}), 400

        # Parse date
        try:
            start_date_obj = datetime.strptime(start_date, '%Y-%m-%d')
        except ValueError:
            return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400

        all_flights_by_date = {}

        # If destination specified, search that route for each day
        if destination:
            for day_offset in range(days):
                search_date = start_date_obj + timedelta(days=day_offset)
                date_str = search_date.strftime('%Y-%m-%d')

                flights = search_specific_destination('ATL', destination, search_date)

                if flights:
                    all_flights_by_date[date_str] = flights

        # Otherwise search all destinations for a single date
        else:
            all_flights = search_from_atl(start_date_obj)
            formatted_flights = []
            for dest_code, dest_info in all_flights.items():
                formatted_flights.extend(dest_info['flights'])
            all_flights_by_date[start_date] = formatted_flights

        return jsonify({
            'origin': 'ATL',
            'destination': destination if destination else 'All',
            'flights_by_date': all_flights_by_date
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'scraper': 'API-based (no browser)'}), 200

if __name__ == '__main__':
    print("Flight Checker API starting...")
    print("Optimized for ATL (Atlanta) searches")
    print("Using direct Frontier API (no browser, no CAPTCHA!)")
    app.run(debug=True, port=5000)
