# 🚀 Complete Setup Guide

## Step-by-Step Instructions

### Step 1: Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/age-group-classification.git
cd age-group-classification
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed flask-3.1.2 opencv-python-4.13.0.92 scikit-learn-1.8.0 ...
```

### Step 4: Download UTKFace Dataset

1. **Visit**: https://susanqq.github.io/UTKFace/
2. **Download**: UTKFace dataset (aligned & cropped)
3. **Extract** to a folder, for example:
   - Windows: `C:\Users\YourName\Downloads\UTKFace`
   - Linux/Mac: `~/Downloads/UTKFace`

### Step 5: Configure Dataset Path

Edit `train_model.py` and update the path:

```python
# Line 15 - Update this path
DATASET_PATH = r"C:\Users\YourName\Downloads\UTKFace"  # Windows
# or
DATASET_PATH = "/home/username/Downloads/UTKFace"      # Linux/Mac
```

### Step 6: Train the Models

```bash
python train_model.py
```

**Expected output:**
```
============================================================
🚀 FAST TRAINING - 5000 IMAGES
============================================================
📥 Loading images...
✓ 500 images...
✓ 1000 images...
...
✓ 5000 images...
✅ Loaded: 5000 images
✓ PCA: 482 components

🎯 Training models...
1️⃣ KNN...
   ✓ Accuracy: 87.25%
2️⃣ SVM...
   ✓ Accuracy: 88.50%
3️⃣ Random Forest...
   ✓ Accuracy: 89.75%

💾 Saving models...

============================================================
✅ TRAINING COMPLETE!
🎯 Best Accuracy: 89.75%
============================================================
```

**Time:** 5-10 minutes

**Generated files:**
- `age_group_knn_model.pkl`
- `age_group_svm_model.pkl`
- `age_group_rf_model.pkl`
- `pca_transform.pkl`
- `feature_scaler.pkl`

### Step 7: Run the Web Application

```bash
python app.py
```

**Expected output:**
```
============================================================
🚀 Age Group Classification Web App
============================================================
✓ Models loaded successfully!

📱 Open your browser and go to:
   http://localhost:5000
   OR
   http://127.0.0.1:5000
============================================================
```

### Step 8: Open in Browser

Open your web browser and navigate to:
```
http://localhost:5000
```

### Step 9: Use the Application

**Option A: Camera Capture**
1. Click "📷 Use Camera"
2. Allow camera permissions
3. Position your face
4. Click "📸 Capture Photo"
5. Click "Predict Age Group"

**Option B: File Upload**
1. Click "📁 Upload File"
2. Select an image or drag & drop
3. Click "Predict Age Group"

## 🎉 You're Done!

Your age classification app is now running!

---

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution:** Make sure virtual environment is activated and dependencies are installed
```bash
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Issue: "FileNotFoundError: UTKFace"
**Solution:** Update the dataset path in `train_model.py` to match your download location

### Issue: "Models not found"
**Solution:** Run `python train_model.py` first to generate model files

### Issue: "Camera not working"
**Solution:** 
- Allow camera permissions in browser
- Try a different browser (Chrome recommended)
- Use file upload instead

### Issue: Port 5000 already in use
**Solution:** Change port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use 5001 instead
```

---

## 📊 System Requirements

- **Python**: 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Disk Space**: 2GB (for dataset + models)
- **OS**: Windows, Linux, or macOS
- **Browser**: Chrome, Firefox, Edge, or Safari
- **Webcam**: Optional (for camera feature)

---

## 🎯 Quick Commands Reference

```bash
# Activate virtual environment
.venv\Scripts\activate              # Windows
source .venv/bin/activate           # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Train models
python train_model.py

# Run web app
python app.py

# Deactivate virtual environment
deactivate
```

---

## 💡 Tips

1. **First time?** Follow steps in order
2. **Training takes time** - Be patient (5-10 minutes)
3. **Use good lighting** for camera capture
4. **Test with multiple images** to see accuracy
5. **Check console** for error messages if something fails

---

## 📞 Need Help?

- Check the main [README.md](README.md)
- Review error messages in terminal
- Ensure all steps were followed
- Verify dataset path is correct
- Make sure models are trained before running app

---

**Happy Classifying! 🎉**
