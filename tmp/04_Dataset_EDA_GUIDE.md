# 📊 Guide - Notebook 4 : Dataset EDA

## 📁 Fichier
`04_Dataset_EDA.ipynb`

---

## 🎯 Objectif

Analyse exploratoire approfondie du dataset de calligraphie arabe.

**Dataset** : 1,684 images (9 styles)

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
DATASET_PATH = '/content/drive/MyDrive/acdb'
OUTPUT_PATH = 'outputs'
```

### 4. Run All

**Temps d'exécution** : 15-20 minutes

---

## 📊 Ce Que le Notebook Fait

1. **Distribution** : Analyse de la répartition
   - Nombre d'images par style
   - Balance du dataset
   - Visualisations (bar chart, pie chart)

2. **Propriétés Images** : Analyse technique
   - Résolutions (min, max, moyenne)
   - Formats de fichiers
   - Tailles en Mo

3. **Qualité** : Évaluation de la qualité
   - Résolution moyenne
   - Netteté
   - Contraste

4. **Preprocessing** : Techniques de préparation
   - Pour classification (512×512)
   - Pour OCR (64×512)
   - Exemples visuels

5. **Data Augmentation** : Augmentation de données
   - Rotation, flip, brightness
   - 8 exemples visuels
   - Pipeline TensorFlow

6. **Statistiques** : Métriques avancées
   - Variance entre styles
   - Score de balance
   - Recommandations

---

## 📈 Résultats Attendus

**Balance** : Excellente (<3% variance)  
**Qualité** : Score 8-9/10  
**Résolution moyenne** : 120-150px hauteur

---

## 💾 Fichiers Générés

- `dataset_statistics.csv` - Stats complètes
- `distribution_charts.png` - Visualisations
- `preprocessing_examples.png` - Exemples preprocessing
- `augmentation_examples.png` - Exemples augmentation

---

## 🎯 Structure

1. Setup & Installation
2. Chargement dataset
3. Distribution et balance
4. Propriétés images
5. Preprocessing
6. Data augmentation
7. Conclusion

---

**Temps** : 15-20 min  
**GPU** : Non requis  
**Résultat** : Dataset documenté et analysé
