import { useState } from 'react'
import './App.css'

function App() {
  const [origin, setOrigin] = useState('')
  const [destination, setDestination] = useState('')
  const [startDate, setStartDate] = useState('')
  const [endDate, setEndDate] = useState('')
  const [flights, setFlights] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleSearch = async () => {
    if (!origin || !destination || !startDate) {
      setError('Please fill in origin, destination, and start date')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const response = await fetch('http://localhost:5000/api/search-flights', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          origin: origin.toUpperCase(),
          destination: destination.toUpperCase(),
          startDate,
          endDate: endDate || null,
        }),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.error || 'Failed to search flights')
      }

      setFlights(data.flights)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <div className="header">
        <h1>✈️ Flight Checker</h1>
        <p>Find the best Frontier flights with your Go Fly Pass</p>
      </div>

      <div className="search-container">
        <div className="search-form">
          <div className="form-row">
            <div className="form-group">
              <label>Origin Airport</label>
              <input
                type="text"
                placeholder="e.g., DEN"
                value={origin}
                onChange={(e) => setOrigin(e.target.value)}
                maxLength={3}
              />
            </div>

            <div className="form-group">
              <label>Destination Airport</label>
              <input
                type="text"
                placeholder="e.g., LAX"
                value={destination}
                onChange={(e) => setDestination(e.target.value)}
                maxLength={3}
              />
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>Start Date</label>
              <input
                type="date"
                value={startDate}
                onChange={(e) => setStartDate(e.target.value)}
              />
            </div>

            <div className="form-group">
              <label>End Date (Optional)</label>
              <input
                type="date"
                value={endDate}
                onChange={(e) => setEndDate(e.target.value)}
              />
            </div>
          </div>

          <button
            className="search-button"
            onClick={handleSearch}
            disabled={loading}
          >
            {loading ? 'Searching...' : 'Search Flights'}
          </button>
        </div>

        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        {flights.length > 0 && (
          <div className="results-container">
            <h2>Available Flights</h2>
            <div className="flights-list">
              {flights.map((flight, index) => (
                <div key={index} className="flight-card">
                  <div className="flight-route">
                    <span className="airport">{flight.origin}</span>
                    <span className="arrow">→</span>
                    <span className="airport">{flight.destination}</span>
                  </div>
                  <div className="flight-details">
                    <div className="detail-item">
                      <span className="label">Date:</span>
                      <span className="value">{flight.date}</span>
                    </div>
                    <div className="detail-item">
                      <span className="label">Departure:</span>
                      <span className="value">{flight.departure_time}</span>
                    </div>
                    <div className="detail-item">
                      <span className="label">Arrival:</span>
                      <span className="value">{flight.arrival_time}</span>
                    </div>
                    <div className="detail-item">
                      <span className="label">Price:</span>
                      <span className="value price">{flight.price}</span>
                    </div>
                  </div>
                  {flight.note && (
                    <div className="flight-note">{flight.note}</div>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default App
