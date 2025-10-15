from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from PIL import Image
import os
from detection import AgeGenderDetector

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Initialize the detector
print("Initializing Age and Gender Detection System...")
try:
    detector = AgeGenderDetector()
    print("System ready!")
except Exception as e:
    print(f"Failed to initialize detector: {e}")
    detector = None

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'message': 'Age and Gender Detection API is running',
        'models_loaded': detector is not None,
        'backend': 'DeepFace + OpenCV'
    })

@app.route('/predict', methods=['POST', 'OPTIONS'])
def predict():
    """
    Main prediction endpoint that receives images and returns age/gender predictions.
    
    Expected input: Form data with 'image' field containing image file
    Returns: JSON with predictions array
    """
    # Handle OPTIONS request for CORS preflight
    if request.method == 'OPTIONS':
        return jsonify({'status': 'ok'}), 200
    
    # Check if detector is initialized
    if detector is None:
        return jsonify({
            'error': 'Detector not initialized',
            'predictions': []
        }), 500
    
    try:
        # Check if image is provided
        if 'image' not in request.files:
            return jsonify({
                'error': 'No image provided',
                'message': 'Please send an image file in the "image" field'
            }), 400
        
        # Get the image file
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({
                'error': 'No image selected',
                'message': 'Please select an image file'
            }), 400
        
        # Read and process the image
        try:
            # Open image with PIL
            image = Image.open(file.stream)
            
            # Convert PIL image to OpenCV format (BGR)
            frame = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
        except Exception as e:
            return jsonify({
                'error': 'Invalid image format',
                'message': f'Could not process image: {str(e)}'
            }), 400
        
        # Process the frame to get predictions
        predictions = detector.process_frame(frame)
        
        # Return results
        return jsonify({
            'success': True,
            'predictions': predictions,
            'faces_detected': len(predictions),
            'message': f'Successfully processed {len(predictions)} face(s)'
        })
    
    except Exception as e:
        print(f"❌ Error in prediction: {e}")
        return jsonify({
            'error': 'Internal server error',
            'message': f'Prediction failed: {str(e)}'
        }), 500

@app.route('/models/status', methods=['GET'])
def models_status():
    """Check the status of loaded models"""
    try:
        if detector is None:
            return jsonify({
                'error': 'Detector not initialized',
                'message': 'DeepFace detector failed to load'
            }), 500
        
        return jsonify({
            'face_detection': 'OpenCV Haar Cascade',
            'gender_detection': 'DeepFace', 
            'age_detection': 'DeepFace',
            'backend': 'DeepFace + OpenCV',
            'status': 'ready'
        })
    except Exception as e:
        return jsonify({
            'error': 'Models not properly loaded',
            'message': str(e)
        }), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Endpoint not found',
        'message': 'The requested endpoint does not exist'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'error': 'Internal server error',
        'message': 'Something went wrong on the server'
    }), 500

if __name__ == '__main__':
    print("\n" + "="*50)
    print("Age and Gender Detection API")
    print("="*50)
    print("Server starting on: http://localhost:5000")
    print("Health check: http://localhost:5000/health")
    print("Prediction endpoint: http://localhost:5000/predict")
    print("Models status: http://localhost:5000/models/status")
    print("="*50)
    print("Ready to receive requests from frontend!")
    print("="*50 + "\n")
    
    # Run the Flask app
    app.run(
        host='0.0.0.0',  # Allow external connections
        port=5000,       # Match frontend expectation
        debug=False,     # Disable debug mode to prevent constant restarts
        threaded=True    # Enable threading for better performance
    )
