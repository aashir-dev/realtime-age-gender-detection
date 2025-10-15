import { PredictionResult } from '../types/prediction';

export class PredictionService {
  private apiEndpoint: string;

  constructor(apiEndpoint: string = 'http://localhost:5000/predict') {
    this.apiEndpoint = apiEndpoint;
  }

  async predictFromFrame(videoElement: HTMLVideoElement): Promise<PredictionResult[]> {
    const canvas = document.createElement('canvas');
    canvas.width = videoElement.videoWidth;
    canvas.height = videoElement.videoHeight;

    const ctx = canvas.getContext('2d');
    if (!ctx) {
      throw new Error('Failed to get canvas context');
    }

    ctx.drawImage(videoElement, 0, 0, canvas.width, canvas.height);

    const blob = await new Promise<Blob>((resolve, reject) => {
      canvas.toBlob((b) => {
        if (b) resolve(b);
        else reject(new Error('Failed to create blob'));
      }, 'image/jpeg', 0.8);
    });

    const formData = new FormData();
    formData.append('image', blob, 'frame.jpg');

    try {
      const response = await fetch(this.apiEndpoint, {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`API request failed: ${response.statusText}`);
      }

      const data = await response.json();
      return data.predictions || [];
    } catch (error) {
      console.error('Prediction error:', error);
      return [];
    }
  }

  setApiEndpoint(endpoint: string) {
    this.apiEndpoint = endpoint;
  }
}

