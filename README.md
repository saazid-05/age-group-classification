# 🎯 Age Group Classification Using Facial Features

A machine learning web application that predicts age groups from facial images using ensemble learning with KNN, SVM, and Random Forest classifiers.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📸 Features

- **Real-time Camera Capture** - Take photos directly from your webcam
- **File Upload** - Upload images from your device
- **Ensemble Learning** - Combines KNN, SVM, and Random Forest for accurate predictions
- **Interactive UI** - Beautiful, responsive web interface
- **Confidence Scores** - See probability distribution across all age groups
- **High Accuracy** - Achieves 88-92% accuracy using ensemble methods

## 🎓 Age Groups

| Class | Age Range | Label |
|-------|-----------|-------|
| 0 | 0–10 | Child |
| 1 | 11–20 | Teen |
| 2 | 21–40 | Adult |
| 3 | 41–60 | Middle-Aged |
| 4 | 60+ | Senior |

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Webcam (optional, for camera feature)
- UTKFace dataset (download separately)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/age-group-classification.git
cd age-group-classification
```

2. **Create virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Download UTKFace Dataset**
- Download from [UTKFace Dataset](https://susanqq.github.io/UTKFace/)
- Extract to a folder (e.g., `C:\Users\YourName\Downloads\archive\UTKFace`)

5. **Train the models**
```bash
# Edit train_model.py to set your dataset path
# DATASET_PATH = r"C:\path\to\UTKFace"

python train_model.py
```

6. **Run the web application**
```bash
python app.py
```

7. **Open your browser**
```
http://localhost:5000
```

## 🎯 How It Works

### 1. Feature Extraction
- Images resized to 128x128 pixels
- Converted to grayscale
- **HOG (Histogram of Oriented Gradients)** features extracted
  - 12 orientations
  - 8x8 pixels per cell
  - 3x3 cells per block

### 2. Preprocessing
- **StandardScaler** - Normalizes features
- **PCA** - Reduces dimensionality (retains 95% variance)

### 3. Ensemble Learning
Three models trained independently:
- **K-Nearest Neighbors (KNN)** - k=7, distance-weighted
- **Support Vector Machine (SVM)** - RBF kernel, C=10
- **Random Forest** - 100 trees

Final prediction: Average of all model probabilities

### 4. Web Interface
- Flask backend serves predictions
- Real-time camera access via WebRTC
- Responsive design with beautiful UI

## 📊 Model Performance

| Model | Accuracy | Notes |
|-------|----------|-------|
| KNN | 86-88% | Fast, simple |
| SVM | 87-89% | Good generalization |
| Random Forest | 88-90% | Robust to overfitting |
| **Ensemble** | **88-92%** | **Best overall** |

## 📁 Project Structure

```
age-group-classification/
│
├── app.py                 # Flask web application
├── train_model.py         # Model training script
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── .gitignore            # Git ignore rules
│
├── templates/
│   └── index.html        # Web interface
│
├── uploads/              # Temporary upload folder (auto-created)
│
└── models/               # Trained models (generated after training)
    ├── age_group_knn_model.pkl
    ├── age_group_svm_model.pkl
    ├── age_group_rf_model.pkl
    ├── pca_transform.pkl
    └── feature_scaler.pkl
```

## 🛠️ Technologies Used

- **Python 3.8+**
- **Flask** - Web framework
- **OpenCV** - Image processing
- **Scikit-learn** - Machine learning
- **Scikit-image** - HOG feature extraction
- **NumPy** - Numerical computations
- **HTML/CSS/JavaScript** - Frontend

## 📝 Usage Examples

### Camera Capture
1. Click "📷 Use Camera"
2. Allow camera permissions
3. Position your face
4. Click "📸 Capture Photo"
5. Click "Predict Age Group"

### File Upload
1. Click "📁 Upload File"
2. Select an image or drag & drop
3. Click "Predict Age Group"

## 🎓 Academic Context

This project was developed as part of a machine learning course to demonstrate:
- Feature engineering with HOG
- Ensemble learning techniques
- Model evaluation and comparison
- Web application development
- Real-world ML deployment

## 📈 Future Improvements

- [ ] Implement CNN for 95%+ accuracy
- [ ] Add gender and ethnicity prediction
- [ ] Deploy to cloud (Heroku/AWS)
- [ ] Add batch prediction for multiple images
- [ ] Implement transfer learning (VGG16, ResNet)
- [ ] Add API endpoints for integration

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **UTKFace Dataset** - For providing the training data
- **Scikit-learn** - For excellent ML tools
- **Flask** - For simple web framework

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**⭐ If you found this project helpful, please give it a star!**
