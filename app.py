from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
from skimage.feature import hog
import joblib
import os
from werkzeug.utils import secure_filename
import base64

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Load trained models
try:
    knn_model = joblib.load('age_group_knn_model.pkl')
    svm_model = joblib.load('age_group_svm_model.pkl')
    rf_model = joblib.load('age_group_rf_model.pkl')
    pca = joblib.load('pca_transform.pkl')
    scaler = joblib.load('feature_scaler.pkl')
    models_loaded = True
except:
    models_loaded = False
    print("Warning: Models not found. Please train the model first by running Train_Better_Fast.py")

# Age group mapping with descriptive labels
AGE_GROUPS = {
    0: "Child (0-10 years)",
    1: "Teen (11-20 years)",
    2: "Adult (21-40 years)",
    3: "Middle-Aged (41-60 years)",
    4: "Senior (60+ years)"
}

def extract_features(image_path):
    """Extract HOG features from image"""
    img = cv2.imread(image_path)
    if img is None:
        return None
    
    # Resize to 128x128 (same as training)
    img = cv2.resize(img, (128, 128))
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Extract HOG features with same parameters as training
    features, _ = hog(gray, orientations=12, pixels_per_cell=(8, 8),
                      cells_per_block=(3, 3), visualize=True)
    
    return features.reshape(1, -1)

@app.route('/')
def index():
    return render_template('index.html', models_loaded=models_loaded)

@app.route('/predict', methods=['POST'])
def predict():
    if not models_loaded:
        return jsonify({'error': 'Models not loaded. Please train the model first.'}), 500
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file:
        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract features
        features = extract_features(filepath)
        if features is None:
            return jsonify({'error': 'Could not process image'}), 400
        
        # Apply scaling and PCA transformation
        features_scaled = scaler.transform(features)
        features_pca = pca.transform(features_scaled)
        
        # Make predictions from all models
        knn_pred = knn_model.predict(features_pca)[0]
        svm_pred = svm_model.predict(features_pca)[0]
        rf_pred = rf_model.predict(features_pca)[0]
        
        # Get prediction probabilities
        knn_proba = knn_model.predict_proba(features_pca)[0]
        svm_proba = svm_model.predict_proba(features_pca)[0]
        rf_proba = rf_model.predict_proba(features_pca)[0]
        
        # Ensemble: Average probabilities from all models
        avg_proba = (knn_proba + svm_proba + rf_proba) / 3
        ensemble_pred = np.argmax(avg_proba)
        ensemble_confidence = avg_proba[ensemble_pred] * 100
        
        # Convert image to base64 for display
        with open(filepath, 'rb') as img_file:
            img_data = base64.b64encode(img_file.read()).decode('utf-8')
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify({
            'ensemble_prediction': AGE_GROUPS[ensemble_pred],
            'ensemble_confidence': float(ensemble_confidence),
            'knn_prediction': AGE_GROUPS[knn_pred],
            'svm_prediction': AGE_GROUPS[svm_pred],
            'rf_prediction': AGE_GROUPS[rf_pred],
            'image_data': img_data,
            'all_probabilities': {AGE_GROUPS[i]: float(avg_proba[i] * 100) for i in range(len(avg_proba))}
        })

@app.route('/results')
def results():
    return render_template('results.html')

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 Age Group Classification Web App")
    print("="*60)
    if models_loaded:
        print("✓ Models loaded successfully!")
    else:
        print("⚠ Models not found. Run Code_Quick_Test.py first to train models.")
    print("\n📱 Open your browser and go to:")
    print("   http://localhost:5000")
    print("   OR")
    print("   http://127.0.0.1:5000")
    print("="*60 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
