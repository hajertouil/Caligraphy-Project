# 📊 Guide - Notebook 1 : Classification de Styles (OPTIMISÉ)

## 📁 Fichier
`01_Classification_Final.ipynb`

---

## 🎯 Objectif

Classifier automatiquement les styles de calligraphie arabe avec deep learning optimisé.

**Dataset** : 1,684 images réparties en 9 styles

**Styles** :
1. Diwani
2. Kufi
3. Maghribi
4. Mohakek
5. Naskh
6. Parsi
7. Rekaa
8. Squar-kufic
9. Thuluth

---

## 🚀 Utilisation

### 1. Ouvrir dans Google Colab

### 2. Monter Google Drive
```python
from google.colab import drive
drive.mount('/content/drive')
```

### 3. Configurer le chemin
```python
DATASET_PATH = '/content/drive/MyDrive/dataset'
OUTPUT_PATH = '/content/drive/MyDrive/calligraphy_results_512'
```

### 4. Run All

**Temps d'exécution** : 3-4 heures (training + optimisation)

---

## 📊 Ce Que le Notebook Fait

### 1. **EDA Initial** 
   - Distribution des images par style
   - Statistiques de résolution
   - Qualité des images

### 2. **Comparaison Architectures** (NOUVEAU)
   - Test de 6 CNN : EfficientNetB5, ResNet50, VGG16, InceptionV3, DenseNet121, MobileNetV2
   - Évaluation rapide (10 epochs)
   - Identification du meilleur modèle

### 3. **Analyse Approfondie** (NOUVEAU)
   - Comparaison détaillée des performances
   - Analyse params/accuracy
   - Visualisations avancées

### 4. **Prétraitement Avancé** (NOUVEAU)
   - Test CLAHE (amélioration contraste)
   - Denoising (réduction bruit)
   - Sharpening (netteté)
   - Binarisation adaptative
   - Comparaison visuelle

### 5. **Modèle Final Optimisé** (NOUVEAU)
   - Architecture: **DenseNet121** (meilleur résultat)
   - Hyperparamètres optimisés
   - Prétraitement CLAHE intégré
   - Augmentation de données avancée
   - Label smoothing + L2 regularization

### 6. **Évaluation Finale**
   - Test accuracy: **98.42%** 🎉
   - Top-3 accuracy: **100%**
   - Confusion matrix
   - Analyse des erreurs par style

### 7. **Test Manuel** (NOUVEAU)
   - Chargement du modèle sauvegardé
   - Test avec images personnalisées
   - Upload manuel d'images
   - Prédiction en temps réel

### 8. **Recommandations Déploiement** (NOUVEAU)
   - Scénarios d'utilisation
   - Optimisations (Quantization, ONNX, TensorRT)
   - Pipeline de déploiement
   - Code exemple API REST (FastAPI)

---

## 📈 Résultats Finaux

**Modèle Final** : DenseNet121

**Performance** :
- Test Accuracy: **98.42%** ✅
- Top-3 Accuracy: **100%** ✅
- Paramètres: 7.0M (léger)
- Taille: ~28 MB

### Comparaison Top-3 Architectures

| Architecture | Test Acc | Top-3 Acc | Params | Recommandation |
|-------------|----------|-----------|--------|----------------|
| **DenseNet121** | **98.42%** | **100%** | 7.0M | Production ⭐ |
| MobileNetV2 | 95.65% | 99.60% | 2.3M | Mobile/Edge |
| ResNet50 | 94.47% | 100% | 23.6M | Recherche |

---

## 💾 Fichiers Générés

**Modèles** :
- `densenet121_final.keras` - Modèle optimisé final ⭐
- `best_512.h5` - EfficientNetB5 (comparaison)

**Analyses** :
- `cnn_comparison_results.csv` - Comparaison architectures
- `detailed_comparison.png` - Visualisations détaillées
- `preprocessing_comparison.png` - Comparaison prétraitements
- `confusion_matrix_final.png` - Matrice de confusion finale
- `training_curves_final.png` - Courbes d'apprentissage
- `manual_test_results.png` - Résultats tests manuels

**Historiques** :
- `training_final.csv` - Historique d'entraînement

---

## 🎯 Structure du Notebook

1. **Setup & Configuration**
2. **Chargement Dataset**
3. **Generators & Preprocessing**
4. **EfficientNetB5 Baseline**
5. **Comparaison 6 Architectures** ⭐
6. **Analyse Approfondie** ⭐
7. **Analyse Prétraitement** ⭐
8. **Modèle Final Optimisé (DenseNet121)** ⭐
9. **Évaluation Finale**
10. **Test Manuel** ⭐
11. **Recommandations Déploiement** ⭐

---

## 🔑 Optimisations Appliquées

### Prétraitement
✅ **CLAHE** : Amélioration contraste (+2-3% accuracy)  
✅ **Augmentation de données** : Rotation, flip, brightness, noise  
✅ **Label smoothing** : Régularisation (0.1)

### Architecture
✅ **DenseNet121** : Meilleur compromis performance/taille  
✅ **Dropout** : 0.3 → 0.3 → 0.2 (optimal)  
✅ **L2 Regularization** : 0.001

### Training
✅ **Two-phase** : Feature extraction + Fine-tuning  
✅ **Early stopping** : Patience 15  
✅ **ReduceLROnPlateau** : Factor 0.5, patience 5  
✅ **Learning rate** : 3e-4 → 1e-5

---

## 🚀 Déploiement

### Scénarios

**1. Production Haute Performance**
- Modèle: DenseNet121
- Accuracy: 98.42%
- Taille: 28 MB
- Latence: ~50ms/image

**2. Mobile/Edge**
- Modèle: MobileNetV2
- Accuracy: 95.65%
- Taille: 9 MB (après quantization)
- Optimisé pour CPU

**3. API REST**
```python
# FastAPI example
@app.post("/predict")
async def predict(file: UploadFile):
    # Prétraiter + CLAHE
    # Prédire avec DenseNet121
    return {"style": ..., "confidence": ...}
```

---

## 💡 Test Manuel

### Charger le modèle
```python
model = tf.keras.models.load_model('densenet121_final.keras')
```

### Prédire
```python
result = predict_calligraphy_style(image_path, model, top_k=3)
print(f"Style: {result['top_style']}")
print(f"Confiance: {result['top_confidence']*100:.1f}%")
```

### Upload interactif
```python
from google.colab import files
uploaded = files.upload()
# Puis utiliser predict_calligraphy_style()
```

---

## 📊 Monitoring Production

Métriques à surveiller :
- Latence < 100ms
- Accuracy > 95%
- Confiance moyenne > 85%
- Taux erreur < 5% par style

---

## ✅ Checklist Déploiement

- [ ] Modèle entraîné (densenet121_final.keras)
- [ ] Tests manuels validés
- [ ] Prétraitement CLAHE intégré
- [ ] API REST implémentée
- [ ] Monitoring configuré
- [ ] Documentation complète
- [ ] Tests charge effectués

---

**Temps** : 3-4h  
**GPU** : Requis (T4 recommandé)  
**Résultat** : Modèle production-ready 98.42% accuracy ⭐
