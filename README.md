# 🧠 AI Age & Gender Detection System

A real-time age and gender detection application using deep learning and computer vision. This project combines a React frontend with a Python backend to provide live facial analysis through your webcam.

![AI Vision Demo](https://img.shields.io/badge/AI-Computer%20Vision-blue)
![React](https://img.shields.io/badge/React-18.3.1-61dafb)
![Python](https://img.shields.io/badge/Python-3.8+-3776ab)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.13.0-orange)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8.1-green)

## 🎯 Features

- **Real-time Face Detection**: Live video feed with instant face recognition
- **Age Prediction**: AI-powered age estimation with age group classification
- **Gender Detection**: Machine learning-based gender identification
- **Modern UI**: Beautiful 3D animated interface with glass-morphism design
- **High Accuracy**: Uses DeepFace neural networks trained on large datasets
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Responsive Design**: Optimized for desktop and mobile devices

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   AI Models     │
│   (React)       │◄──►│   (Python)      │◄──►│   (DeepFace)    │
│   Port 5173     │    │   Port 5000     │    │   (TensorFlow)  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### Technology Stack

**Frontend:**
- React 18.3.1 with TypeScript
- Three.js for 3D animations
- Tailwind CSS for styling
- Vite for build tooling

**Backend:**
- Python 3.8+ with Flask
- DeepFace for AI predictions
- OpenCV for computer vision
- TensorFlow for neural networks

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** with pip
- **Node.js 16+** with npm
- **Webcam** for live detection
- **Internet connection** (for initial model downloads)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-age-gender-detection.git
   cd ai-age-gender-detection
   ```

2. **Set up the Python backend**
   ```bash
   cd "deep learning/backend"
   pip install -r requirements.txt
   python app.py
   ```

3. **Set up the React frontend** (in a new terminal)
   ```bash
   cd "deep learning"
   npm install
   npm run dev
   ```

4. **Access the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:5000

## 📱 How to Use

1. **Start both servers** (backend and frontend)
2. **Open your browser** to the frontend URL
3. **Allow camera permissions** when prompted
4. **Point your face** at the camera
5. **View real-time predictions** with age groups and gender

## 🔧 API Endpoints

### Health Check
```http
GET /health
```
Returns system status and model information.

### Prediction
```http
POST /predict
Content-Type: multipart/form-data

Body: image file
```
Returns age and gender predictions for detected faces.

### Models Status
```http
GET /models/status
```
Returns information about loaded AI models.

## 🧠 AI Models

This project uses **DeepFace**, which includes:

- **Face Detection**: OpenCV Haar Cascades
- **Age Prediction**: Pre-trained CNN models
- **Gender Detection**: Neural networks trained on large datasets
- **Backend**: TensorFlow for model inference

### Model Features
- **Age Grouping**: Converts exact ages to ranges (0-5, 6-12, 18-25, etc.)
- **Prediction Smoothing**: Averages recent results for stability
- **Confidence Scoring**: Indicates prediction reliability
- **Multi-face Support**: Can detect and analyze multiple faces

## 🎨 UI Features

- **3D Animated Background**: Particle field with geometric shapes
- **Real-time Annotations**: Live face detection rectangles
- **Glass-morphism Design**: Modern, professional interface
- **Responsive Layout**: Works on all screen sizes
- **Settings Panel**: Configurable API endpoints
- **Error Handling**: Comprehensive error states and loading indicators

## 📊 Performance

- **Real-time Processing**: 500ms prediction intervals
- **High Accuracy**: DeepFace models trained on millions of faces
- **Optimized Inference**: Efficient neural network processing
- **Memory Management**: Proper cleanup and resource handling

## 🛠️ Development

### Project Structure
```
ai-age-gender-detection/
├── deep learning/
│   ├── backend/
│   │   ├── app.py              # Flask API server
│   │   ├── detection.py        # AI detection engine
│   │   ├── requirements.txt    # Python dependencies
│   │   └── test_backend.py     # API testing script
│   ├── src/
│   │   ├── components/         # React components
│   │   ├── hooks/             # Custom React hooks
│   │   ├── services/          # API services
│   │   └── types/             # TypeScript interfaces
│   ├── package.json           # Node.js dependencies
│   └── vite.config.ts         # Build configuration
└── README.md                  # This file
```

### Running Tests
```bash
# Test the backend API
cd "deep learning/backend"
python test_backend.py
```

### Building for Production
```bash
# Build the frontend
cd "deep learning"
npm run build
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **DeepFace** for the AI models and computer vision capabilities
- **OpenCV** for face detection algorithms
- **TensorFlow** for the deep learning framework
- **React Three Fiber** for 3D graphics
- **Tailwind CSS** for styling

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/ai-age-gender-detection/issues) page
2. Create a new issue with detailed information
3. Include system information and error messages

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/ai-age-gender-detection&type=Date)](https://star-history.com/#yourusername/ai-age-gender-detection&Date)

---

**Made with ❤️ using Deep Learning and Computer Vision**
