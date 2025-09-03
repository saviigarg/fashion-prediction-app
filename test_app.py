import requests
import base64
import json

def test_health_endpoint():
    """Test the health endpoint"""
    try:
        response = requests.get('http://localhost:5000/api/health')
        print(f"Health check: {response.status_code} - {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def test_prediction_endpoint():
    """Test the prediction endpoint with a dummy image"""
    try:
        # Create a simple test image (1x1 pixel)
        from PIL import Image
        import io
        
        img = Image.new('RGB', (1, 1), color='red')
        img_buffer = io.BytesIO()
        img.save(img_buffer, format='PNG')
        img_data = base64.b64encode(img_buffer.getvalue()).decode()
        
        response = requests.post('http://localhost:5000/api/predict', 
                               json={'image': img_data})
        
        print(f"Prediction test: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Predicted: {result['predicted_category']} (confidence: {result['confidence']})")
            return True
        else:
            print(f"Error: {response.json()}")
            return False
    except Exception as e:
        print(f"Prediction test failed: {e}")
        return False

if __name__ == '__main__':
    print("Testing Fashion Prediction API...")
    print("Note: Make sure the Flask app is running on localhost:5000")
    
    # Test endpoints
    health_ok = test_health_endpoint()
    prediction_ok = test_prediction_endpoint()
    
    if health_ok and prediction_ok:
        print("✅ All tests passed!")
    else:
        print("❌ Some tests failed")