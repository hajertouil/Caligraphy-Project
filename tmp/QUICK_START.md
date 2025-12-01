# 🚀 Quick Start Guide - Arabic Calligraphy Recognition

## ⚡ Setup rapide (5 minutes)

### 1. Installation des dépendances

```bash
# Cloner le repository
git clone <your-repo-url>
cd <repo-name>

# Installer les packages requis
pip install -r requirements.txt
```

### 2. Structure des données

Assurez-vous que votre dataset est organisé ainsi :

```
workspace/
├── diwani/          # Images style Diwani
├── kufi/            # Images style Kufi
├── maghribi/        # Images style Maghribi
├── mohakek/         # Images style Mohakek
├── naskh/           # Images style Naskh
├── parsi/           # Images style Parsi
├── rekaa/           # Images style Rekaa
├── squar-kufic/     # Images style Squar-Kufic
└── thuluth/         # Images style Thuluth
```

---

## 📊 Exécuter l'Analyse Exploratoire

### Option 1 : Jupyter Notebook

```bash
jupyter notebook Notebooks/01_EDA_Analysis.ipynb
```

**Ajustements nécessaires :**
- Modifier `DATASET_PATH` selon votre structure
- Exécuter toutes les cellules séquentiellement

### Option 2 : Google Colab

1. Uploader le notebook sur Google Drive
2. Ouvrir avec Google Colab
3. Monter Google Drive :
   ```python
   from google.colab import drive
   drive.mount('/content/drive')
   ```
4. Ajuster `DATASET_PATH` vers votre Drive

**Sorties générées :**
- `dataset_metadata.csv` : Métadonnées complètes
- `train_split.csv` : Split d'entraînement
- `val_split.csv` : Split de validation
- `test_split.csv` : Split de test

---

## 🤖 Entraîner le Modèle de Classification

### Utiliser le Notebook 02

```bash
jupyter notebook Notebooks/02_Classification_Final.ipynb
```

**Configuration importante :**

```python
# Paramètres par défaut (optimisés)
IMG_SIZE = 512          # Résolution haute pour détails calligraphiques
BATCH_SIZE = 8          # Ajuster selon votre GPU
EPOCHS = 50
LEARNING_RATE = 3e-4
```

**Ajuster selon votre matériel :**

| GPU | IMG_SIZE | BATCH_SIZE |
|-----|----------|------------|
| Tesla T4 (Colab) | 512 | 8 |
| V100 | 512 | 16 |
| RTX 3090 | 768 | 12 |
| CPU only | 224 | 4 |

**Temps d'entraînement estimé :**
- Tesla T4 : ~2-3 heures (50 epochs)
- V100 : ~1-1.5 heures
- CPU : ~10-12 heures (non recommandé)

**Fichiers sauvegardés :**
- `best_512.h5` : Meilleur modèle (selon validation accuracy)
- `confusion_matrix_512.png` : Matrice de confusion
- Historique d'entraînement

---

## 🔍 Diagnostic (Si nécessaire)

Si votre modèle montre un écart entre validation et test accuracy :

```bash
jupyter notebook Notebooks/03_DIAGNOSTIC_Dataset_Problem.ipynb
```

**Ce notebook analyse :**
- Différences de distribution entre splits
- Similarité visuelle entre styles
- Problèmes de preprocessing
- Recommandations d'amélioration

---

## 📝 Annotation pour OCR

### Démarrer l'annotation

```bash
jupyter notebook Notebooks/04_Annotation_OCR.ipynb
```

**Workflow :**
1. Interface interactive s'affiche
2. Image présentée avec style
3. Taper le texte arabe correspondant
4. Appuyer sur "Suivant"
5. Annotations sauvées automatiquement dans `annotations.txt`

**Styles annotés :**
- ✅ Kufi
- ✅ Rekaa
- ✅ Maghribi
- ✅ Naskh
- ❌ Squar-Kufic (exclu - non lisible)

**Tips pour annotation rapide :**
- Utiliser un clavier arabe virtuel
- Prendre des pauses toutes les 50 images
- Vérifier la qualité toutes les 100 annotations

---

## 📦 Utiliser le Modèle Entraîné

### Prédire le style d'une nouvelle image

```python
import tensorflow as tf
import cv2
import albumentations as A

# Charger le modèle
model = tf.keras.models.load_model('path/to/best_512.h5')

# Preprocessing
transform = A.Compose([
    A.LongestMaxSize(max_size=512),
    A.PadIfNeeded(512, 512, border_mode=cv2.BORDER_CONSTANT, value=(255,255,255)),
    A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

# Charger et préparer image
img = cv2.imread('nouvelle_image.jpg')
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img = transform(image=img)['image']
img = np.expand_dims(img, axis=0)

# Prédiction
STYLES = ['diwani', 'kufi', 'maghribi', 'mohakek', 'naskh', 
          'parsi', 'rekaa', 'squar-kufic', 'thuluth']
prediction = model.predict(img)
predicted_style = STYLES[np.argmax(prediction)]
confidence = np.max(prediction) * 100

print(f"Style prédit : {predicted_style}")
print(f"Confiance : {confidence:.2f}%")
```

### Script de prédiction simple

Créer `predict.py` :

```python
#!/usr/bin/env python3
import sys
import tensorflow as tf
import cv2
import numpy as np
import albumentations as A

def predict_style(image_path, model_path='best_512.h5'):
    # Charger modèle
    model = tf.keras.models.load_model(model_path)
    
    # Transformer
    transform = A.Compose([
        A.LongestMaxSize(max_size=512),
        A.PadIfNeeded(512, 512, border_mode=cv2.BORDER_CONSTANT, value=(255,255,255)),
        A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    
    # Charger image
    img = cv2.imread(image_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = transform(image=img)['image']
    img = np.expand_dims(img, axis=0)
    
    # Prédire
    STYLES = ['diwani', 'kufi', 'maghribi', 'mohakek', 'naskh', 
              'parsi', 'rekaa', 'squar-kufic', 'thuluth']
    prediction = model.predict(img, verbose=0)
    
    # Top 3 prédictions
    top3_idx = np.argsort(prediction[0])[::-1][:3]
    
    print(f"\n📊 Prédictions pour : {image_path}\n")
    for i, idx in enumerate(top3_idx, 1):
        print(f"{i}. {STYLES[idx]:15} {prediction[0][idx]*100:6.2f}%")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python predict.py <image_path> [model_path]")
        sys.exit(1)
    
    image_path = sys.argv[1]
    model_path = sys.argv[2] if len(sys.argv) > 2 else 'best_512.h5'
    
    predict_style(image_path, model_path)
```

**Utiliser le script :**
```bash
python predict.py mon_image.jpg
# ou
python predict.py mon_image.jpg path/to/custom_model.h5
```

---

## 🐛 Troubleshooting

### Erreur : Out of Memory (OOM)

**Solution 1 : Réduire batch size**
```python
BATCH_SIZE = 4  # ou 2
```

**Solution 2 : Réduire résolution**
```python
IMG_SIZE = 384  # au lieu de 512
```

**Solution 3 : Utiliser mixed precision**
```python
from tensorflow.keras import mixed_precision
policy = mixed_precision.Policy('mixed_float16')
mixed_precision.set_global_policy(policy)
```

### Erreur : CUDA/cuDNN non trouvé

**Solution :**
```bash
# Vérifier installation TensorFlow GPU
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"

# Si vide, installer TensorFlow GPU
pip install tensorflow-gpu
```

### Erreur : Module 'albumentations' not found

**Solution :**
```bash
pip install albumentations opencv-python-headless
```

### Warning : Image ratio extrême

**Cause :** Image avec ratio width/height très différent de 1
**Solution :** Le padding gère automatiquement, mais vérifier visuellement

---

## 📈 Checklist de Démarrage

### Phase 1 : Setup (10 min)
- [ ] Repository cloné
- [ ] Dependencies installées (`pip install -r requirements.txt`)
- [ ] Dataset organisé correctement
- [ ] GPU disponible (vérifier avec `nvidia-smi` ou en Colab)

### Phase 2 : EDA (30 min)
- [ ] Notebook 01 exécuté
- [ ] Métadonnées générées (CSV files)
- [ ] Visualisations vérifiées
- [ ] Anomalies identifiées

### Phase 3 : Classification (2-3 heures)
- [ ] Notebook 02 configuré (paths, hyperparamètres)
- [ ] Modèle entraîné (2 phases)
- [ ] Métriques évaluées
- [ ] Meilleur modèle sauvegardé

### Phase 4 : Diagnostic (si nécessaire, 30 min)
- [ ] Notebook 03 exécuté
- [ ] Problèmes identifiés
- [ ] Solutions proposées testées

### Phase 5 : Annotation OCR (variable)
- [ ] Notebook 04 lancé
- [ ] 50+ images annotées (test)
- [ ] Workflow optimisé
- [ ] Annotations sauvegardées

---

## 🎯 Objectifs par Jour

### Jour 1 : Setup et EDA
- Setup environnement
- Exécuter Notebook 01
- Comprendre le dataset
- Identifier les défis

### Jour 2-3 : Classification
- Configurer et entraîner modèle (Notebook 02)
- Évaluer performance
- Analyser résultats
- Optimiser si nécessaire

### Jour 4 : Diagnostic et Optimisation
- Exécuter Notebook 03 si problèmes
- Tester solutions (ViT, résolution, etc.)
- Documenter résultats

### Jour 5+ : Annotation OCR
- Commencer annotations (Notebook 04)
- 100-200 images par jour
- Valider qualité régulièrement

---

## 📚 Ressources Rapides

### Commandes Essentielles

```bash
# Vérifier GPU
nvidia-smi

# Lancer Jupyter
jupyter notebook

# Installer package manquant
pip install <package>

# Voir GPU dans TensorFlow
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

### Liens Utiles

- [TensorFlow Guide](https://www.tensorflow.org/guide)
- [Albumentations Docs](https://albumentations.ai/docs/)
- [Google Colab](https://colab.research.google.com/)
- [EasyOCR Docs](https://github.com/JaidedAI/EasyOCR)

### Contacts Support

- **Issues GitHub** : Pour bugs et questions techniques
- **Documentation** : Voir README.md et NOTEBOOKS_ANALYSIS.md
- **FAQ** : (à créer selon besoins)

---

## ✅ Checklist Finale Avant Déploiement

- [ ] Modèle entraîné et validé
- [ ] Performance acceptable (>75% test accuracy idéalement)
- [ ] Annotations OCR complètes (minimum par style)
- [ ] Pipeline de prédiction testé
- [ ] Documentation mise à jour
- [ ] Code nettoyé et commenté
- [ ] Requirements.txt complet
- [ ] README à jour avec résultats

---

**Bon courage ! 🚀**

Si vous avez des questions, consultez `NOTEBOOKS_ANALYSIS.md` pour des détails techniques ou `README.md` pour une vue d'ensemble complète.
