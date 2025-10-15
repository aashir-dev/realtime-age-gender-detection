export interface FaceDetection {
  x: number;
  y: number;
  width: number;
  height: number;
}

export interface PredictionResult {
  age: number;
  gender: string;
  confidence: number;
  face: FaceDetection;
}
