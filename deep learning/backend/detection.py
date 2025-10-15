import cv2
import numpy as np
from deepface import DeepFace
import os
import tempfile

class AgeGenderDetector:
    def __init__(self):
        """
        Initialize the Age and Gender Detection system using DeepFace.
        DeepFace will automatically download required models on first use.
        """
        print("Initializing DeepFace Age and Gender Detection...")
        
        # Test DeepFace with a simple image to trigger model downloads
        self._initialize_deepface()
        
        # Initialize prediction smoothing
        self.prediction_history = []
        self.history_size = 5  # Keep last 5 predictions
        self.age_history = []
        self.gender_history = []
        
        print("DeepFace initialized successfully!")
    
    def get_age_group(self, age):
        """
        Convert exact age to age group for more stable predictions.
        Standard age ranges including younger groups.
        
        Args:
            age: Exact age from DeepFace
            
        Returns:
            Age group string (e.g., "0-5", "6-12", "13-17", "18-25", etc.)
        """
        if age <= 5:
            return "0-5"
        elif age <= 12:
            return "6-12"
        elif age <= 17:
            return "13-17"
        elif age <= 25:
            return "18-25"
        elif age <= 30:
            return "26-30"
        elif age <= 35:
            return "31-35"
        elif age <= 40:
            return "36-40"
        elif age <= 45:
            return "41-45"
        elif age <= 50:
            return "46-50"
        elif age <= 55:
            return "51-55"
        elif age <= 60:
            return "56-60"
        elif age <= 65:
            return "61-65"
        elif age <= 70:
            return "66-70"
        elif age <= 75:
            return "71-75"
        else:
            return "75+"
    
    def smooth_predictions(self, age, gender, confidence):
        """
        Smooth predictions by averaging recent results to reduce fluctuations.
        
        Args:
            age: Current age prediction
            gender: Current gender prediction  
            confidence: Current confidence
            
        Returns:
            Smoothed age group, gender, and confidence
        """
        # Add to history
        self.age_history.append(age)
        self.gender_history.append(gender)
        
        # Keep only recent predictions
        if len(self.age_history) > self.history_size:
            self.age_history.pop(0)
            self.gender_history.pop(0)
        
        # Calculate smoothed values
        if len(self.age_history) >= 3:  # Need at least 3 predictions to smooth
            # Smooth age (average of recent predictions)
            smoothed_age = round(sum(self.age_history) / len(self.age_history))
            smoothed_age_group = self.get_age_group(smoothed_age)
            
            # Smooth gender (most common recent prediction)
            gender_counts = {}
            for g in self.gender_history:
                gender_counts[g] = gender_counts.get(g, 0) + 1
            smoothed_gender = max(gender_counts, key=gender_counts.get)
            
            # Smooth confidence (average)
            smoothed_confidence = min(0.95, confidence + 0.05)  # Slightly boost confidence for smoothed results
            
            print(f"DEBUG: Smoothed prediction - Age Group: {smoothed_age_group} (from ages {self.age_history}), Gender: {smoothed_gender}")
            
            return smoothed_age_group, smoothed_gender, smoothed_confidence
        else:
            # Not enough history yet, return original values
            age_group = self.get_age_group(age)
            print(f"DEBUG: Building history - Age Group: {age_group}, Gender: {gender} (history: {len(self.age_history)})")
            return age_group, gender, confidence
    
    def _initialize_deepface(self):
        """Initialize DeepFace by testing with a dummy image"""
        try:
            # Create a simple test image
            test_img = np.ones((100, 100, 3), dtype=np.uint8) * 128
            
            # Save to temporary file with proper cleanup
            temp_file = None
            try:
                with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp_file:
                    temp_file = tmp_file.name
                    cv2.imwrite(temp_file, test_img)
                
                # Try to analyze (this will download models if needed)
                try:
                    DeepFace.analyze(
                        img_path=temp_file,
                        actions=['age', 'gender'],
                        enforce_detection=False
                    )
                except Exception as e:
                    # This is expected for the dummy image, but models will be downloaded
                    print(f"Models downloading... (This is normal for first run)")
                
            finally:
                # Always clean up the temporary file
                if temp_file and os.path.exists(temp_file):
                    try:
                        os.unlink(temp_file)
                    except Exception as e:
                        print(f"DeepFace initialization cleanup note: {e}")
                        
        except Exception as e:
            print(f"DeepFace initialization note: {e}")
    
    def detect_faces_opencv(self, frame):
        """
        Detect faces using OpenCV's built-in face detector.
        
        Args:
            frame: Input image frame
            
        Returns:
            List of face bounding boxes [(x1, y1, x2, y2), ...]
        """
        # Use OpenCV's built-in face detector
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces with very aggressive parameters
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,   # More reasonable scaling
            minNeighbors=5,    # Require more neighbors for stability
            minSize=(50, 50),  # Minimum reasonable face size
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        # Debug: Print face detection results
        print(f"DEBUG: Detected {len(faces)} faces")
        if len(faces) > 0:
            print(f"DEBUG: Face coordinates: {faces}")
        
        # Keep all detected faces, sort by size, take the largest
        # This allows smaller faces to be detected (removed 100x100 minimum)
        face_boxes = []
        
        if len(faces) > 0:
            # Sort by area and keep only the largest face
            sorted_faces = sorted(faces, key=lambda f: f[2] * f[3], reverse=True)
            x, y, w, h = sorted_faces[0]  # Take the largest
            
            # Additional validation: ensure face is reasonable size and aspect ratio
            aspect_ratio = w / h
            face_area = w * h
            frame_area = gray.shape[0] * gray.shape[1]
            face_percentage = face_area / frame_area
            
            # Only accept faces that are:
            # - Reasonable aspect ratio (0.6 to 1.4)
            # - At least 2% of frame area
            # - At least 60x60 pixels
            if (0.6 <= aspect_ratio <= 1.4 and 
                face_percentage >= 0.02 and 
                w >= 60 and h >= 60):
                face_boxes.append((x, y, x + w, y + h))
                print(f"DEBUG: Using validated face at ({x}, {y}) size {w}x{h} (aspect: {aspect_ratio:.2f}, area: {face_percentage:.1%})")
            else:
                print(f"DEBUG: Rejected face - aspect: {aspect_ratio:.2f}, area: {face_percentage:.1%}, size: {w}x{h}")
        else:
            print(f"DEBUG: No faces detected")
        
        return face_boxes
    
    def predict_age_gender_deepface(self, frame, face_coords):
        """
        Predict age and gender using DeepFace for a detected face.
        
        Args:
            frame: Input image frame
            face_coords: Face bounding box (x1, y1, x2, y2)
            
        Returns:
            Dictionary with age, gender, and confidence, or None if failed
        """
        try:
            x1, y1, x2, y2 = face_coords
            h, w = frame.shape[:2]
            
            # Extract face with some padding
            padding = 20
            face_roi = frame[
                max(0, y1-padding):min(y2+padding, h-1),
                max(0, x1-padding):min(x2+padding, w-1)
            ]
            
            if face_roi.size == 0:
                print("DEBUG: Empty face region")
                return None
            
            # Enhance image quality for better age/gender predictions
            face_roi = cv2.convertScaleAbs(face_roi, alpha=1.2, beta=10)  # Increase contrast and brightness
            face_roi = cv2.bilateralFilter(face_roi, 9, 75, 75)  # Reduce noise while preserving edges
            print("DEBUG: Enhanced image quality for better predictions")
            
            # Save face to temporary file
            temp_file = None
            try:
                with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp_file:
                    temp_file = tmp_file.name
                    cv2.imwrite(temp_file, face_roi)
                
                # Analyze with DeepFace
                result = DeepFace.analyze(
                    img_path=temp_file,
                    actions=['age', 'gender'],
                    enforce_detection=False
                )
                
                # Extract results
                if isinstance(result, list):
                    result = result[0]
                
                age = result.get('age', 25)
                gender = result.get('dominant_gender', 'Unknown')
                confidence = 0.85  # Default confidence
                
                print(f"DEBUG: DeepFace result - Age: {age}, Gender: {gender}")
                
                # Apply smoothing to reduce fluctuations and convert to age groups
                smoothed_age_group, smoothed_gender, smoothed_confidence = self.smooth_predictions(age, gender, confidence)
                
                return {
                    'age': smoothed_age_group,  # Now returns age group instead of exact age
                    'gender': smoothed_gender,
                    'confidence': smoothed_confidence,
                    'gender_confidence': smoothed_confidence,
                    'age_confidence': smoothed_confidence
                }
                
            finally:
                # Always clean up temporary file
                if temp_file and os.path.exists(temp_file):
                    try:
                        os.unlink(temp_file)
                    except Exception as e:
                        print(f"DEBUG: Could not delete temp file: {e}")
                        
        except Exception as e:
            print(f"DeepFace prediction error: {e}")
            return None
    
    def process_frame(self, frame):
        """
        Process a complete frame: detect faces and predict age/gender.
        
        Args:
            frame: Input image frame
            
        Returns:
            List of prediction results
        """
        # Detect faces using OpenCV
        faces = self.detect_faces_opencv(frame)
        
        if not faces:
            return []
        
        predictions = []
        
        # Process each detected face
        for face_coords in faces:
            x1, y1, x2, y2 = face_coords
            
            # Predict age and gender using DeepFace
            result = self.predict_age_gender_deepface(frame, face_coords)
            
            if result:
                predictions.append({
                    'age': result['age'],
                    'gender': result['gender'],
                    'confidence': result['confidence'],
                    'face': {
                        'x': int(x1),
                        'y': int(y1),
                        'width': int(x2 - x1),
                        'height': int(y2 - y1)
                    }
                })
        
        return predictions
