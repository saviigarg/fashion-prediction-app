from flask import Flask, request, jsonify, render_template
import os
import base64
from PIL import Image
import io
import random

app = Flask(__name__)

# Fashion categories for prediction
FASHION_CATEGORIES = [
    'T-shirt/top', 'Trouser', 'Pullover', 'Dress', 'Coat',
    'Sandal', 'Shirt', 'Sneaker', 'Bag', 'Ankle boot'
]

# Mock prediction function (replace with actual model)
def predict_fashion(image_data):
    """Mock fashion prediction - returns random category with confidence"""
    category = random.choice(FASHION_CATEGORIES)
    confidence = round(random.uniform(0.7, 0.95), 2)
    return {
        'predicted_category': category,
        'confidence': confidence,
        'all_predictions': {cat: round(random.uniform(0.1, 0.9), 2) for cat in FASHION_CATEGORIES}
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image provided'}), 400
        
        # Remove data URL prefix if present
        if image_data.startswith('data:image'):
            image_data = image_data.split(',')[1]
        
        # Decode base64 image
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        
        # Get prediction
        result = predict_fashion(image)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))