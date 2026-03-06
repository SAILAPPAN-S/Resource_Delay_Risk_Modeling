# Resource Delay Risk Prediction

A machine learning application that predicts project delays based on resource allocation and project complexity metrics. The system uses XGBoost to classify delay risk levels and provides a React-based web interface for easy interaction.

## Project Overview

This application helps project managers identify high-risk projects early by analyzing team size, workload, complexity, deadlines, and historical delay patterns.

## Features

- **ML Model**: XGBoost classifier for delay risk prediction
- **REST API**: Flask backend with CORS support for risk assessment
- **Web UI**: React + Vite frontend for interactive predictions
- **Risk Classification**: LOW, MEDIUM, HIGH risk levels
- **Probability Scores**: Detailed risk probability percentages

## Project Structure

```
Resource_Delay_Risk/
├── backend/
│   ├── app.py              # Flask API server
│   ├── train_model.py      # Model training script
│   ├── model.ipynb         # Model development notebook
│   ├── dataset.py          # Dataset utilities
│   └── operations_synthetic.csv # Training data
├── frontend/
│   ├── src/                # React components
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── App.css
│   │   └── index.css
│   ├── public/             # Static assets
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── eslint.config.js
│   └── README.md
└── README.md
```

## Tech Stack

### Backend
- **Flask**: Web framework
- **XGBoost**: Machine learning model
- **Pandas**: Data processing
- **Scikit-learn**: Preprocessing and model utilities
- **Joblib**: Model serialization

### Frontend
- **React 19**: UI library
- **Vite**: Build tool
- **ESLint**: Code linting

## Setup & Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install flask flask-cors xgboost pandas scikit-learn joblib numpy
```

4. Train the model (if needed):
```bash
python train_model.py
```

5. Start the API server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## API Endpoints

### Health Check
```
GET /health
```

Response:
```json
{
  "status": "healthy",
  "model": "delay_risk_v1"
}
```

### Predict Delay Risk
```
POST /predict
Content-Type: application/json
```

Request Body:
```json
{
  "team_size": 5,
  "workload_hours": 200,
  "complexity_score": 7.5,
  "deadline_gap": 14,
  "past_delay": 1
}
```

Response:
```json
{
  "risk_probability": 45.85,
  "risk_level": "MEDIUM",
  "confidence": 0.92
}
```

## Model Features

- **team_size**: Number of team members
- **workload_hours**: Total estimated work hours
- **complexity_score**: Project complexity (0-10 scale)
- **deadline_gap**: Days between start and deadline
- **past_delay**: Historical delay count (0 or 1)
- **workload_per_person**: Derived feature (workload_hours / team_size)

## Risk Levels

- **LOW**: Risk probability < 30%
- **MEDIUM**: Risk probability 30-70%
- **HIGH**: Risk probability > 70%

## Development

### Running Tests
```bash
# Backend tests
cd backend
pytest

# Frontend linting
cd frontend
npm run lint
```

### Building for Production

Frontend:
```bash
cd frontend
npm run build
```

## Model Training

To retrain the model with new data:

```bash
cd backend
python train_model.py
```

This will update `delay_risk_model.pkl` and `scaler.pkl`

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## Future Enhancements

- [ ] Add database for prediction history
- [ ] Implement user authentication
- [ ] Add data visualization dashboard
- [ ] Deploy to cloud platform
- [ ] Add API documentation (Swagger/OpenAPI)
- [ ] Implement continuous model monitoring

## License

MIT License

## Contact

For questions or issues, please open an issue on the repository.
