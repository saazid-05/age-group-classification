"""
Fast training with better parameters - 5000 images for speed
"""
import os
import cv2
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from skimage.feature import hog
import joblib
import warnings
warnings.filterwarnings("ignore")

DATASET_PATH = r"C:\Users\saazi\Downloads\archive\UTKFace"

def get_age_group(age):
    if age <= 10:
        return 0
    elif age <= 20:
        return 1
    elif age <= 40:
        return 2
    elif age <= 60:
        return 3
    else:
        return 4

print("="*60)
print("🚀 FAST TRAINING - 5000 IMAGES")
print("="*60)

images = []
labels = []
MAX_IMAGES = 5000

print("\n📥 Loading images...")
count = 0
for file in os.listdir(DATASET_PATH):
    if count >= MAX_IMAGES:
        break
    if file.endswith((".jpg", ".png", ".jpeg")):
        try:
            age = int(file.split("_")[0])
            age_group = get_age_group(age)
            img_path = os.path.join(DATASET_PATH, file)
            img = cv2.imread(img_path)
            if img is None:
                continue
            img = cv2.resize(img, (128, 128))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features, _ = hog(gray, orientations=12, pixels_per_cell=(8, 8),
                              cells_per_block=(3, 3), visualize=True)
            images.append(features)
            labels.append(age_group)
            count += 1
            if count % 500 == 0:
                print(f"✓ {count} images...")
        except:
            continue

images = np.array(images)
labels = np.array(labels)

print(f"\n✅ Loaded: {len(images)} images")

# Preprocessing
scaler = StandardScaler()
images_scaled = scaler.fit_transform(images)

pca = PCA(n_components=0.95)
images_pca = pca.fit_transform(images_scaled)
print(f"✓ PCA: {images_pca.shape[1]} components")

# Split
X_train, X_test, y_train, y_test = train_test_split(
    images_pca, labels, test_size=0.2, random_state=42, stratify=labels
)

# Train models
print("\n🎯 Training models...")

print("1️⃣ KNN...")
knn = KNeighborsClassifier(n_neighbors=7, weights='distance')
knn.fit(X_train, y_train)
knn_acc = accuracy_score(y_test, knn.predict(X_test))
print(f"   ✓ Accuracy: {knn_acc*100:.2f}%")

print("2️⃣ SVM...")
svm = SVC(kernel='rbf', C=10, probability=True, random_state=42)
svm.fit(X_train, y_train)
svm_acc = accuracy_score(y_test, svm.predict(X_test))
print(f"   ✓ Accuracy: {svm_acc*100:.2f}%")

print("3️⃣ Random Forest...")
rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
rf_acc = accuracy_score(y_test, rf.predict(X_test))
print(f"   ✓ Accuracy: {rf_acc*100:.2f}%")

# Save
print("\n💾 Saving models...")
joblib.dump(knn, "age_group_knn_model.pkl")
joblib.dump(svm, "age_group_svm_model.pkl")
joblib.dump(rf, "age_group_rf_model.pkl")
joblib.dump(pca, "pca_transform.pkl")
joblib.dump(scaler, "feature_scaler.pkl")

print("\n" + "="*60)
print("✅ TRAINING COMPLETE!")
print(f"🎯 Best Accuracy: {max(knn_acc, svm_acc, rf_acc)*100:.2f}%")
print("\n💡 Restart web app to use new models!")
print("="*60)
