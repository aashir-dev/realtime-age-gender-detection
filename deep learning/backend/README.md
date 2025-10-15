# Age and Gender Detection Backend

This backend provides an API for real-time age and gender detection using OpenCV and pre-trained deep learning models.

## 📁 Project Structure

```
backend/
├── models/                    # Model files directory
│   ├── opencv_face_detector.pbtxt
│   ├── opencv_face_detector_uint8.pb
│   ├── age_deploy.prototxt
│   ├── age_net.caffemodel
│   ├── gender_deploy.prototxt
│   └── gender_net.caffemodel
├── app.py                    # Main Flask application
├── detection.py              # Age/Gender detection logic
├── test_backend.py           # Test script
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## 🚀 Setup Instructions

### 1. Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Add Model Files

**IMPORTANT**: You need to extract your zip file and place the 6 model files in the `models/` directory:

- `opencv_face_detector.pbtxt`
- `opencv_face_detector_uint8.pb`
- `age_deploy.prototxt`
- `age_net.caffemodel`
- `gender_deploy.prototxt`
- `gender_net.caffemodel`

### 3. Run the Backend

```bash
python app.py
```

The server will start on `http://localhost:5000`

## 🔗 API Endpoints

### Health Check
- **URL**: `GET /health`
- **Response**: Server status and health information

### Models Status
- **URL**: `GET /models/status`
- **Response**: Information about loaded models and categories

### Prediction
- **URL**: `POST /predict`
- **Input**: Form data with `image` field containing image file
- **Response**: JSON with age/gender predictions

#### Example Response:
```json
{
  "success": true,
  "predictions": [
    {
      "age": "(25-32)",
      "gender": "Male",
      "confidence": 0.85,
      "face": {
        "x": 100,
        "y": 50,
        "width": 150,
        "height": 200
      }
    }
  ],
  "faces_detected": 1,
  "message": "Successfully processed 1 face(s)"
}
```

## 🧪 Testing

Run the test script to verify everything is working:

```bash
python test_backend.py
```

## 🎯 Frontend Integration

The frontend is already configured to connect to this backend:

- **Frontend URL**: `http://localhost:5173`
- **Backend URL**: `http://localhost:5000`
- **API Endpoint**: `http://localhost:5000/predict`

## 📊 Age Categories

The system predicts age in these ranges:
- (0-2)
- (4-6)
- (8-12)
- (15-20)
- (25-32)
- (38-43)
- (48-53)
- (60-100)

## 👥 Gender Categories

- Male
- Female

## 🔧 Configuration

- **Face Detection Confidence**: 0.7 (adjustable in `detection.py`)
- **Face Padding**: 20 pixels (adjustable in `detection.py`)
- **Server Port**: 5000 (configurable in `app.py`)

## 🐛 Troubleshooting

### Common Issues:

1. **Models not found**: Ensure all 6 model files are in the `models/` directory
2. **Import errors**: Install all dependencies with `pip install -r requirements.txt`
3. **Port already in use**: Change the port in `app.py` or stop other services using port 5000
4. **CORS errors**: The Flask-CORS is already configured for frontend communication

### Debug Mode:

The server runs in debug mode by default. Check the console for detailed error messages.

## 📝 Notes

- The system uses OpenCV DNN for face detection
- Age and gender models are trained on the Adience dataset
- Face detection uses a confidence threshold of 0.7
- The API supports multiple faces in a single image
- All predictions include confidence scores
