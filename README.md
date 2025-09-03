# Fashion Prediction Web App

A simple web application that predicts fashion item categories from uploaded images.

## Features
- Upload images via drag-and-drop or file selection
- Real-time fashion item prediction
- Confidence scores for predictions
- Responsive web interface

## API Endpoints

### POST /api/predict
Predicts fashion category from uploaded image.

**Request:**
```json
{
  "image": "base64_encoded_image_data"
}
```

**Response:**
```json
{
  "predicted_category": "T-shirt/top",
  "confidence": 0.85,
  "all_predictions": {
    "T-shirt/top": 0.85,
    "Shirt": 0.12,
    "Pullover": 0.03
  }
}
```

### GET /api/health
Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open http://localhost:5000 in your browser

## Deployment

This app is configured for deployment on platforms like Vercel, Render, or Railway.

## Fashion Categories
- T-shirt/top
- Trouser
- Pullover
- Dress
- Coat
- Sandal
- Shirt
- Sneaker
- Bag
- Ankle boot