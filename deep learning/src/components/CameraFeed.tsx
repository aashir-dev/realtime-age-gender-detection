import { useEffect, useRef } from 'react';
import { PredictionResult } from '../types/prediction';

interface CameraFeedProps {
  videoRef: React.RefObject<HTMLVideoElement>;
  predictions: PredictionResult[];
  isActive: boolean;
}

export const CameraFeed = ({ videoRef, predictions, isActive }: CameraFeedProps) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    if (!canvasRef.current || !videoRef.current || !isActive) return;

    const canvas = canvasRef.current;
    const video = videoRef.current;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const updateCanvas = () => {
      if (video.videoWidth && video.videoHeight) {
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
      }

      ctx.clearRect(0, 0, canvas.width, canvas.height);

      predictions.forEach((prediction) => {
        const { face, age, gender, confidence } = prediction;

        // Draw the face detection rectangle (this will be flipped, which is correct)
        ctx.strokeStyle = '#00ff88';
        ctx.lineWidth = 3;
        ctx.shadowColor = '#00ff88';
        ctx.shadowBlur = 10;
        ctx.strokeRect(face.x, face.y, face.width, face.height);

        ctx.shadowBlur = 0;
        
        // For text, we need to counter the flip effect
        ctx.save();
        
        // Flip the context back to normal for text drawing
        ctx.translate(canvas.width, 0);
        ctx.scale(-1, 1);
        
        // Now draw text with flipped coordinates
        const padding = 12;
        const lineHeight = 24;
        const textY = face.y - 15;

        const ageText = `Age: ${age}`;
        const genderText = `Gender: ${gender}`;
        const confidenceText = `${(confidence * 100).toFixed(0)}%`;

        const maxWidth = Math.max(
          ctx.measureText(ageText).width,
          ctx.measureText(genderText).width,
          ctx.measureText(confidenceText).width
        );

        const bgWidth = maxWidth + padding * 2;
        const bgHeight = lineHeight * 3 + padding;
        
        // Calculate flipped coordinates for text background
        const bgX = canvas.width - (face.x + bgWidth);
        const bgY = textY - bgHeight;

        // Draw text background
        ctx.fillStyle = 'rgba(0, 0, 0, 0.75)';
        ctx.fillRect(bgX, bgY, bgWidth, bgHeight);

        // Draw text
        ctx.font = 'bold 18px Inter, system-ui, sans-serif';
        ctx.fillStyle = '#00ff88';
        ctx.fillText(ageText, bgX + padding, bgY + padding + 18);
        ctx.fillText(genderText, bgX + padding, bgY + padding + 18 + lineHeight);

        ctx.font = '14px Inter, system-ui, sans-serif';
        ctx.fillStyle = '#ffffff';
        ctx.fillText(confidenceText, bgX + padding, bgY + padding + 18 + lineHeight * 2);
        
        ctx.restore();
      });
    };

    const interval = setInterval(updateCanvas, 50);
    return () => clearInterval(interval);
  }, [predictions, isActive, videoRef]);

  return (
    <div className="relative w-full h-full flex items-center justify-center">
      <video
        ref={videoRef}
        playsInline
        muted
        className="w-full h-full object-cover rounded-lg scale-x-[-1]"
      />
      <canvas
        ref={canvasRef}
        className="absolute top-0 left-0 w-full h-full pointer-events-none scale-x-[-1]"
      />
    </div>
  );
};
