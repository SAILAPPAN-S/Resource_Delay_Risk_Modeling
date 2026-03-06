import { useState } from 'react'
import './App.css'

function App() {
  const [formData, setFormData] = useState({
    team_size: '',
    workload_hours: '',
    complexity_score: '',
    deadline_gap: '',
    past_delay: '0'
  })
  
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await fetch('http://localhost:5000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData)
      })

      if (!response.ok) {
        throw new Error('Failed to get prediction')
      }

      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const getRiskColor = (level) => {
    switch(level) {
      case 'LOW': return '#10b981'
      case 'MEDIUM': return '#f59e0b'
      case 'HIGH': return '#ef4444'
      default: return '#6b7280'
    }
  }

  return (
    <div className="app">
      <div className="container">
        <h1>Project Delay Risk Predictor</h1>
        <p className="subtitle">Predict the risk of project delays using ML</p>

        <form onSubmit={handleSubmit} className="prediction-form">
          <div className="form-group">
            <label htmlFor="team_size">Team Size</label>
            <input
              type="number"
              id="team_size"
              name="team_size"
              value={formData.team_size}
              onChange={handleChange}
              placeholder="e.g., 5"
              min="1"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="workload_hours">Workload (Hours)</label>
            <input
              type="number"
              id="workload_hours"
              name="workload_hours"
              value={formData.workload_hours}
              onChange={handleChange}
              placeholder="e.g., 200"
              min="1"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="complexity_score">Complexity Score (1-10)</label>
            <input
              type="number"
              id="complexity_score"
              name="complexity_score"
              value={formData.complexity_score}
              onChange={handleChange}
              placeholder="e.g., 7"
              min="1"
              max="10"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="deadline_gap">Deadline Gap (Days)</label>
            <input
              type="number"
              id="deadline_gap"
              name="deadline_gap"
              value={formData.deadline_gap}
              onChange={handleChange}
              placeholder="e.g., 14"
              min="1"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="past_delay">Past Delays</label>
            <select
              id="past_delay"
              name="past_delay"
              value={formData.past_delay}
              onChange={handleChange}
              required
            >
              <option value="0">No past delays</option>
              <option value="1">Has past delays</option>
            </select>
          </div>

          <button type="submit" className="submit-btn" disabled={loading}>
            {loading ? 'Analyzing...' : 'Predict Risk'}
          </button>
        </form>

        {error && (
          <div className="error-message">
            <strong>Error:</strong> {error}
          </div>
        )}

        {result && (
          <div className="result-card">
            <h2>Prediction Result</h2>
            <div className="risk-badge" style={{ backgroundColor: getRiskColor(result.risk_level) }}>
              <span className="risk-level">{result.risk_level} RISK</span>
              <span className="risk-score">{result.risk_percent}</span>
            </div>
            
            {result.recommendations && result.recommendations.length > 0 && (
              <div className="recommendations">
                <h3>Recommendations</h3>
                <ul>
                  {result.recommendations.map((rec, index) => (
                    <li key={index}>{rec}</li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App
