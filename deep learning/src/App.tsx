import { useState, useEffect, useRef } from 'react';
import { Camera, CameraOff, Settings, X } from 'lucide-react';
import { Background3D } from './components/Background3D';
import { CameraFeed } from './components/CameraFeed';
import { useCamera } from './hooks/useCamera';
import { PredictionService } from './services/predictionService';
import { PredictionResult } from './types/prediction';

function App() {
  const { videoRef, isActive, isLoading, error, startCamera, stopCamera } = useCamera();
  const [predictions, setPredictions] = useState<PredictionResult[]>([]);
  const [apiEndpoint, setApiEndpoint] = useState('http://localhost:5000/predict');
  const [showSettings, setShowSettings] = useState(false);
  const predictionServiceRef = useRef(new PredictionService());

  useEffect(() => {
    if (!isActive || !videoRef.current) return;

    const interval = setInterval(async () => {
      if (videoRef.current && videoRef.current.readyState === 4) {
        try {
          const results = await predictionServiceRef.current.predictFromFrame(videoRef.current);
          setPredictions(results);
        } catch (err) {
          console.error('Prediction failed:', err);
        }
      }
    }, 500);

    return () => clearInterval(interval);
  }, [isActive, videoRef]);

  const handleToggleCamera = () => {
    if (isActive) {
      stopCamera();
      setPredictions([]);
    } else {
      startCamera();
    }
  };

  const handleApiEndpointChange = (newEndpoint: string) => {
    setApiEndpoint(newEndpoint);
    predictionServiceRef.current.setApiEndpoint(newEndpoint);
  };

  return (
    <div className="min-h-screen relative overflow-hidden">
      <Background3D />

      <div className="relative z-10 min-h-screen flex flex-col">
        <header className="bg-gradient-to-r from-slate-900/80 to-slate-800/80 backdrop-blur-md border-b border-slate-700/50">
          <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gradient-to-br from-emerald-400 to-cyan-500 rounded-lg flex items-center justify-center">
                <Camera className="w-6 h-6 text-slate-900" />
              </div>
              <div>
                <h1 className="text-2xl font-bold text-white">AI Vision</h1>
                <p className="text-sm text-slate-400">Real-time Age & Gender Detection</p>
              </div>
            </div>

            <button
              onClick={() => setShowSettings(!showSettings)}
              className="p-2 rounded-lg bg-slate-700/50 hover:bg-slate-600/50 transition-colors text-white"
            >
              <Settings className="w-5 h-5" />
            </button>
          </div>
        </header>

        {showSettings && (
          <div className="max-w-7xl mx-auto px-6 py-4">
            <div className="bg-slate-900/80 backdrop-blur-md rounded-lg border border-slate-700/50 p-6">
              <h3 className="text-lg font-semibold text-white mb-4">Settings</h3>

              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-slate-300 mb-2">
                    API Endpoint
                  </label>
                  <input
                    type="text"
                    value={apiEndpoint}
                    onChange={(e) => handleApiEndpointChange(e.target.value)}
                    className="w-full px-4 py-2 bg-slate-800 border border-slate-700 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-emerald-500"
                    placeholder="http://localhost:5000/predict"
                  />
                </div>

              </div>
            </div>
          </div>
        )}

        <main className="flex-1 flex items-center justify-center px-6 py-8">
          <div className="w-full max-w-5xl">
            <div className="bg-slate-900/80 backdrop-blur-md rounded-2xl border border-slate-700/50 overflow-hidden shadow-2xl">
              <div className="aspect-video relative">
                {/* Always render the video element but hide it when inactive */}
                <div className={`absolute inset-0 ${isActive ? 'block' : 'hidden'}`}>
                  <CameraFeed
                    videoRef={videoRef}
                    predictions={predictions}
                    isActive={isActive}
                  />
                  {isActive && (
                    <button
                      onClick={stopCamera}
                      className="absolute top-4 right-4 p-2 bg-red-500/90 hover:bg-red-600 rounded-full text-white transition-all shadow-lg hover:shadow-xl"
                      title="Close Camera"
                    >
                      <X className="w-5 h-5" />
                    </button>
                  )}
                </div>

                {/* Show inactive state when camera is not active */}
                {!isActive && (
                  <div className="absolute inset-0 flex flex-col items-center justify-center p-12 space-y-6">
                    <div className="w-24 h-24 bg-gradient-to-br from-emerald-400 to-cyan-500 rounded-full flex items-center justify-center">
                      <CameraOff className="w-12 h-12 text-slate-900" />
                    </div>
                    <div className="text-center space-y-2">
                      <h2 className="text-2xl font-bold text-white">Camera Inactive</h2>
                      <p className="text-slate-400 max-w-md">
                        Click the button below to start the camera and begin real-time age and gender detection
                      </p>
                    </div>
                    {error && (
                      <div className="bg-red-500/10 border border-red-500/30 rounded-lg px-4 py-3">
                        <p className="text-red-400 text-sm">{error}</p>
                      </div>
                    )}
                  </div>
                )}
              </div>

              <div className="bg-slate-950/50 backdrop-blur-sm border-t border-slate-700/50 p-6">
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-4">
                    <div className="flex items-center space-x-2">
                      <div className={`w-3 h-3 rounded-full ${isActive ? 'bg-emerald-500 animate-pulse' : 'bg-slate-600'}`} />
                      <span className="text-sm text-slate-300">
                        {isActive ? 'Detecting...' : 'Standby'}
                      </span>
                    </div>
                    {isActive && predictions.length > 0 && (
                      <div className="text-sm text-slate-400">
                        {predictions.length} {predictions.length === 1 ? 'face' : 'faces'} detected
                      </div>
                    )}
                  </div>

                  <button
                    onClick={handleToggleCamera}
                    disabled={isLoading}
                    className={`
                      flex items-center space-x-2 px-6 py-3 rounded-lg font-medium transition-all
                      ${isActive
                        ? 'bg-red-500 hover:bg-red-600 text-white'
                        : 'bg-gradient-to-r from-emerald-500 to-cyan-500 hover:from-emerald-600 hover:to-cyan-600 text-slate-900'
                      }
                      disabled:opacity-50 disabled:cursor-not-allowed
                    `}
                  >
                    {isActive ? (
                      <>
                        <CameraOff className="w-5 h-5" />
                        <span>Stop Camera</span>
                      </>
                    ) : (
                      <>
                        <Camera className="w-5 h-5" />
                        <span>{isLoading ? 'Starting...' : 'Start Camera'}</span>
                      </>
                    )}
                  </button>
                </div>
              </div>
            </div>

            <div className="mt-8 bg-slate-900/60 backdrop-blur-md rounded-xl border border-slate-700/50 p-6">
              <h3 className="text-lg font-semibold text-white mb-3">How It Works</h3>
              <div className="grid md:grid-cols-3 gap-6">
                <div className="space-y-2">
                  <div className="w-10 h-10 bg-emerald-500/20 rounded-lg flex items-center justify-center">
                    <span className="text-emerald-400 font-bold">1</span>
                  </div>
                  <h4 className="text-white font-medium">Capture</h4>
                  <p className="text-sm text-slate-400">
                    Live video feed captures frames from your camera in real-time
                  </p>
                </div>
                <div className="space-y-2">
                  <div className="w-10 h-10 bg-cyan-500/20 rounded-lg flex items-center justify-center">
                    <span className="text-cyan-400 font-bold">2</span>
                  </div>
                  <h4 className="text-white font-medium">Analyze</h4>
                  <p className="text-sm text-slate-400">
                    AI models detect faces and predict age and gender with confidence scores
                  </p>
                </div>
                <div className="space-y-2">
                  <div className="w-10 h-10 bg-blue-500/20 rounded-lg flex items-center justify-center">
                    <span className="text-blue-400 font-bold">3</span>
                  </div>
                  <h4 className="text-white font-medium">Display</h4>
                  <p className="text-sm text-slate-400">
                    Results appear instantly with face tracking rectangles and predictions
                  </p>
                </div>
              </div>
            </div>
          </div>
        </main>

        <footer className="bg-slate-900/60 backdrop-blur-md border-t border-slate-700/50 py-4">
          <div className="max-w-7xl mx-auto px-6 text-center text-sm text-slate-400">
            Powered by Deep Learning, OpenCV, and Computer Vision
          </div>
        </footer>
      </div>
    </div>
  );
}

export default App;
