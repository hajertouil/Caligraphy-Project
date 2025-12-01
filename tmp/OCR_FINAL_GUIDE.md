# 🎯 Guide - Notebook OCR Final (Baseline Comparison)

## 📘 Vue d'Ensemble

**Notebook**: `08_OCR_FINAL_Baseline_Comparison.ipynb`

### Objectif

Notebook **simple, fonctionnel et prêt pour déploiement** qui:
- ✅ Évalue **EasyOCR baseline** (arabe pré-entraîné)
- ✅ Évalue **Kraken baseline** (arabe pré-entraîné)  
- ✅ Compare performances sur 603 images (4 styles)
- ✅ Choisit automatiquement le meilleur modèle
- ✅ Prépare fonction de déploiement

**PAS de fine-tuning** - Seulement modèles baseline (simples et fiables)

---

## 🚀 Démarrage Rapide

### 1. Ouvrir dans Google Colab

```
Notebooks/08_OCR_FINAL_Baseline_Comparison.ipynb
```

### 2. Activer GPU

```
Runtime → Change runtime type → GPU (T4)
```

### 3. Configurer Paths

```python
CONFIG = {
    'annotations': '/content/drive/MyDrive/Notebooks/annotations_cleaned.txt',
    'dataset': '/content/drive/MyDrive/dataset',
    'output': '/content/drive/MyDrive/ocr_final_results',
    'test_size': 100,  # ou None pour tout tester
}
```

### 4. Exécuter

```
Runtime → Run all
```

**Durée**: 15-25 minutes (selon test_size)

---

## 📊 Structure du Notebook

### Section 1: Installation & Configuration
- Installation EasyOCR, Kraken, dépendances
- Configuration paths et paramètres
- Vérification GPU

### Section 2: Chargement Données
- Parse `annotations_cleaned.txt`
- Filtrage 4 styles (Kufi, Rekaa, Maghribi, Naskh)
- Vérification existence images
- Échantillonnage test

### Section 3: EasyOCR Baseline
- Chargement modèle arabe pré-entraîné
- Évaluation complète
- Métriques: CER, WER, Accuracy, Vitesse

### Section 4: Kraken Baseline
- Chargement modèle arabe pré-entraîné
- Évaluation complète
- Métriques: CER, WER, Accuracy, Vitesse
- Gestion erreurs si non disponible

### Section 5: Comparaison & Visualisations
- Tableau comparatif
- 7 visualisations:
  1. CER par modèle
  2. WER par modèle
  3. Accuracy par modèle
  4. CER par style
  5. Distribution CER
  6. Temps traitement
  7. Boxplot CER

### Section 6: Exemples Prédictions
- Visualisation bonnes prédictions
- Visualisation mauvaises prédictions
- Images annotées avec métriques

### Section 7: Choix Meilleur Modèle
- Score composite pondéré
- Sélection automatique
- Configuration déploiement

### Section 8: Préparation Déploiement
- Fonction `ocr_production()` prête
- Tests finaux
- Validation

### Section 9: Résumé & Export
- Rapport complet
- Liste fichiers générés
- Instructions déploiement

---

## 📈 Résultats Attendus

### EasyOCR Baseline

| Métrique | Valeur Attendue |
|----------|----------------|
| **CER** | 25-35% |
| **WER** | 30-45% |
| **Accuracy** | 10-25% |
| **Vitesse** | 0.5-1.5s/image |

**Avantages**:
- ✅ Très stable
- ✅ API simple
- ✅ Installation facile
- ✅ Rapide

**Inconvénients**:
- ⚠️ CER moyen/élevé
- ⚠️ Pas optimisé calligraphie

### Kraken Baseline

| Métrique | Valeur Attendue |
|----------|----------------|
| **CER** | 20-30% |
| **WER** | 25-40% |
| **Accuracy** | 15-30% |
| **Vitesse** | 1-3s/image |

**Avantages**:
- ✅ Meilleur CER
- ✅ Segmentation avancée
- ✅ Spécialisé manuscrits

**Inconvénients**:
- ⚠️ Plus lent
- ⚠️ Installation complexe
- ⚠️ Peut échouer sur certaines images

---

## 📊 Fichiers Générés

### Dans `ocr_final_results/`

```
ocr_final_results/
├── all_results.csv                    # Toutes prédictions (détaillées)
├── comparison_summary.csv             # Tableau comparatif
├── comparison_visualizations.png      # 7 graphiques
├── good_predictions.png               # Succès
├── bad_predictions.png                # Échecs
└── deployment_config.json             # Config déploiement
```

### all_results.csv

Colonnes:
- `model`: Nom modèle (EasyOCR/Kraken)
- `image_path`: Chemin image
- `style`: Style calligraphie
- `ground_truth`: Texte attendu
- `prediction`: Texte prédit
- `cer`: Character Error Rate
- `wer`: Word Error Rate
- `exact_match`: Booléen (prédiction exacte)
- `time_sec`: Temps traitement

### deployment_config.json

```json
{
  "best_model": "EasyOCR",
  "model_scores": {
    "EasyOCR": -0.5234,
    "Kraken": -0.6128
  },
  "test_date": "2025-10-16T14:32:00",
  "test_size": 100,
  "styles": ["kufi", "rekaa", "maghribi", "naskh"]
}
```

---

## 🎯 Utilisation Résultats

### 1. Analyser Comparaison

```python
import pandas as pd

# Charger résultats
df = pd.read_csv('ocr_final_results/all_results.csv')

# Comparer modèles
print(df.groupby('model')[['cer', 'wer', 'exact_match']].mean())

# Par style
print(df.groupby(['model', 'style'])['cer'].mean())
```

### 2. Identifier Problèmes

```python
# Pires prédictions
worst = df.nlargest(20, 'cer')
print(worst[['model', 'style', 'ground_truth', 'prediction', 'cer']])

# Par style
for style in ['kufi', 'rekaa', 'maghribi', 'naskh']:
    style_data = df[df['style'] == style]
    print(f"{style}: CER moyen = {style_data['cer'].mean():.2%}")
```

### 3. Choisir Modèle

```python
import json

# Charger config
with open('ocr_final_results/deployment_config.json') as f:
    config = json.load(f)

best = config['best_model']
print(f"Meilleur modèle: {best}")
```

---

## 🚀 Déploiement

### Option 1: Script Python Simple

```python
import easyocr
import cv2

# Initialiser
reader = easyocr.Reader(['ar'], gpu=True)

def ocr_predict(image_path):
    """Prédire texte arabe"""
    img = cv2.imread(image_path)
    result = reader.readtext(img, detail=0)
    return ' '.join(result) if result else ''

# Utiliser
text = ocr_predict('image.jpg')
print(text)
```

### Option 2: API Flask

```python
from flask import Flask, request, jsonify
import easyocr
import cv2
import numpy as np

app = Flask(__name__)
reader = easyocr.Reader(['ar'], gpu=True)

@app.route('/ocr', methods=['POST'])
def predict():
    # Recevoir image
    file = request.files['image']
    npimg = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
    
    # Prédire
    result = reader.readtext(img, detail=0)
    text = ' '.join(result)
    
    return jsonify({'text': text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

**Tester**:
```bash
curl -X POST -F "image=@test.jpg" http://localhost:5000/ocr
```

### Option 3: FastAPI (Plus Moderne)

```python
from fastapi import FastAPI, File, UploadFile
import easyocr
import cv2
import numpy as np

app = FastAPI()
reader = easyocr.Reader(['ar'], gpu=True)

@app.post("/ocr")
async def predict(file: UploadFile = File(...)):
    # Lire image
    contents = await file.read()
    npimg = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
    
    # OCR
    result = reader.readtext(img, detail=0)
    text = ' '.join(result)
    
    return {"text": text}
```

**Lancer**:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Option 4: Docker

**Dockerfile**:
```dockerfile
FROM python:3.9-slim

# Dépendances système
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0

# Dépendances Python
COPY requirements.txt .
RUN pip install -r requirements.txt

# Code
COPY app.py .

# Port
EXPOSE 5000

# Lancer
CMD ["python", "app.py"]
```

**requirements.txt**:
```
easyocr==1.7.0
flask==2.3.0
opencv-python-headless==4.8.0
```

**Build et run**:
```bash
docker build -t ocr-api .
docker run -p 5000:5000 ocr-api
```

---

## 🔧 Configuration Avancée

### Tester sur Sous-ensemble

```python
CONFIG = {
    'test_size': 50,  # Seulement 50 images pour test rapide
}
```

### Tester Tout le Dataset

```python
CONFIG = {
    'test_size': None,  # Toutes les 603 images
}
```

### Styles Spécifiques

```python
CONFIG = {
    'styles': ['kufi', 'naskh'],  # Seulement 2 styles
}
```

---

## 📊 Interprétation Métriques

### CER (Character Error Rate)

```
CER = (insertions + deletions + substitutions) / total_characters
```

**Exemples**:
- `CER = 0%` : Prédiction parfaite
- `CER = 10%` : Excellent (1 erreur sur 10 caractères)
- `CER = 25%` : Bon (1 erreur sur 4 caractères)
- `CER = 50%` : Moyen (1 erreur sur 2 caractères)
- `CER = 100%+` : Mauvais (plus d'erreurs que de caractères)

### WER (Word Error Rate)

Similaire à CER mais au niveau mots.

**Exemples**:
- `WER = 0%` : Tous les mots corrects
- `WER = 20%` : 1 mot sur 5 incorrect
- `WER = 50%` : 1 mot sur 2 incorrect

### Accuracy (Exact Match)

Pourcentage de prédictions **exactement** identiques au ground truth.

**Exemples**:
- `Acc = 100%` : Toutes parfaites
- `Acc = 20%` : 1 sur 5 parfaite
- `Acc = 5%` : 1 sur 20 parfaite

---

## 💡 Recommandations

### Selon Résultats

| Si CER EasyOCR | Action |
|----------------|--------|
| **< 20%** | ✅ Excellent, déployer EasyOCR |
| **20-30%** | ✅ Bon, déployer EasyOCR |
| **30-40%** | ⚠️ Moyen, tester Kraken |
| **> 40%** | ❌ Mauvais, essayer preprocessing |

| Si CER Kraken | Action |
|---------------|--------|
| **< 15%** | ✅ Excellent, déployer Kraken |
| **15-25%** | ✅ Bon, déployer Kraken |
| **25-35%** | ⚠️ Moyen, comparer avec EasyOCR |
| **> 35%** | ❌ Mauvais, utiliser EasyOCR |

### Améliorer Performances

Si résultats insatisfaisants:

1. **Preprocessing Images**
   ```python
   # Binarisation
   gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
   binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
   
   # CLAHE
   clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
   enhanced = clahe.apply(gray)
   ```

2. **Augmenter Annotations**
   - Utiliser Notebook 04 pour annoter plus d'images
   - Objectif: >1000 images par style

3. **Ensemble Voting**
   ```python
   # Combiner prédictions
   pred1 = easyocr_predict(img)
   pred2 = kraken_predict(img)
   
   # Voter ou moyenner
   final = vote([pred1, pred2])
   ```

4. **Post-correction**
   ```python
   # Dictionnaire corrections
   corrections = {
       'أ': 'ا', 'إ': 'ا', 'آ': 'ا'
   }
   for old, new in corrections.items():
       text = text.replace(old, new)
   ```

---

## 🛠️ Troubleshooting

### Problème: Kraken échoue

**Symptôme**: Erreurs lors de l'évaluation Kraken

**Solution**:
```python
# Le notebook gère automatiquement
# Continue avec EasyOCR uniquement
# Pas de problème !
```

### Problème: Out of Memory

**Solution**:
```python
# Réduire test_size
CONFIG['test_size'] = 50  # Au lieu de 100 ou None
```

### Problème: Trop lent

**Solution**:
```python
# Vérifier GPU
print(torch.cuda.is_available())  # Doit être True

# Ou réduire test_size
CONFIG['test_size'] = 30
```

### Problème: Annotations non trouvées

**Solution**:
```python
# Vérifier path
!ls /content/drive/MyDrive/Notebooks/annotations_cleaned.txt

# Ajuster CONFIG
CONFIG['annotations'] = 'CORRECT_PATH'
```

### Problème: Images manquantes

**Solution**:
```python
# Le notebook gère automatiquement
# Supprime les images manquantes
# Pas d'action requise
```

---

## ✅ Checklist Utilisation

### Avant Exécution

- [ ] GPU Colab activé
- [ ] Drive monté
- [ ] Annotations accessibles
- [ ] Dataset présent
- [ ] Paths configurés

### Pendant Exécution

- [ ] Installation réussie
- [ ] Données chargées (603 annotations)
- [ ] Images vérifiées
- [ ] EasyOCR évalué
- [ ] Kraken évalué (ou skippé)
- [ ] Visualisations générées

### Après Exécution

- [ ] Résultats analysés
- [ ] Meilleur modèle identifié
- [ ] Fichiers sauvegardés
- [ ] Fonction déploiement testée
- [ ] Configuration déploiement exportée

---

## 📚 Ressources

### Documentation

- **EasyOCR**: https://github.com/JaidedAI/EasyOCR
- **Kraken**: https://kraken.re/
- **Flask**: https://flask.palletsprojects.com/
- **FastAPI**: https://fastapi.tiangolo.com/

### Papers

- EasyOCR: Simple OCR for multiple languages
- Kraken: OCR toolkit for historical documents
- CER/WER: Standard OCR metrics

---

## 🎯 Résumé

### Ce que fait ce notebook

✅ **Évalue** 2 modèles baseline (EasyOCR, Kraken)  
✅ **Compare** performances (CER, WER, vitesse)  
✅ **Visualise** résultats (7 graphiques)  
✅ **Choisit** meilleur modèle automatiquement  
✅ **Prépare** fonction déploiement  
✅ **Exporte** configuration complète

### Ce qu'il NE fait PAS

❌ Fine-tuning (trop complexe et instable)  
❌ Preprocessing avancé (peut être ajouté après)  
❌ Augmentation données (Notebook 04 pour ça)

### Durée totale

- **Installation**: 2-3 min
- **Chargement données**: 1-2 min
- **EasyOCR évaluation**: 5-10 min (100 images)
- **Kraken évaluation**: 5-15 min (100 images)
- **Visualisations**: 1-2 min
- **Total**: **15-25 minutes**

### Résultats

- 📊 Métriques complètes par modèle et style
- 📈 7 visualisations comparatives
- 🏆 Choix automatique meilleur modèle
- 🚀 Fonction déploiement prête
- 💾 Configuration exportée

---

**✅ Notebook simple, fonctionnel et prêt pour production !**

Pas de fine-tuning compliqué, juste des modèles baseline fiables et déployables.
