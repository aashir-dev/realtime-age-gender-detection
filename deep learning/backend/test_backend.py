#!/usr/bin/env python3
"""
Test script for the Age and Gender Detection backend.
This script tests the backend API endpoints.
"""

import requests
import json
import os
from PIL import Image
import numpy as np

def test_health_endpoint():
    """Test the health check endpoint"""
    print("🔍 Testing health endpoint...")
    try:
        response = requests.get('http://localhost:5000/health')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data['message']}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_models_status():
    """Test the models status endpoint"""
    print("🔍 Testing models status endpoint...")
    try:
        response = requests.get('http://localhost:5000/models/status')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Models status: {data}")
            return True
        else:
            print(f"❌ Models status failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Models status error: {e}")
        return False

def create_test_image():
    """Create a simple test image"""
    # Create a simple test image (100x100 pixels, RGB)
    img_array = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
    img = Image.fromarray(img_array)
    
    # Save to temporary file
    test_image_path = 'test_image.jpg'
    img.save(test_image_path)
    return test_image_path

def test_prediction_endpoint():
    """Test the prediction endpoint"""
    print("🔍 Testing prediction endpoint...")
    try:
        # Create a test image
        test_image_path = create_test_image()
        
        # Send image to prediction endpoint
        with open(test_image_path, 'rb') as f:
            files = {'image': f}
            response = requests.post('http://localhost:5000/predict', files=files)
        
        # Clean up test image
        os.remove(test_image_path)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Prediction test passed: {data['message']}")
            print(f"📊 Faces detected: {data['faces_detected']}")
            return True
        else:
            print(f"❌ Prediction test failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Prediction test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Starting Backend Tests")
    print("="*40)
    
    # Test endpoints
    health_ok = test_health_endpoint()
    models_ok = test_models_status()
    prediction_ok = test_prediction_endpoint()
    
    print("\n" + "="*40)
    print("📊 Test Results:")
    print(f"Health Check: {'✅ PASS' if health_ok else '❌ FAIL'}")
    print(f"Models Status: {'✅ PASS' if models_ok else '❌ FAIL'}")
    print(f"Prediction: {'✅ PASS' if prediction_ok else '❌ FAIL'}")
    
    if all([health_ok, models_ok, prediction_ok]):
        print("\n🎉 All tests passed! Backend is working correctly.")
    else:
        print("\n⚠️  Some tests failed. Check the backend setup.")
    
    print("="*40)

if __name__ == '__main__':
    main()
