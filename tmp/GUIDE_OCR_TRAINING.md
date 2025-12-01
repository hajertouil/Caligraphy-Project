# 📘 Guide Complet - Fine-tuning OCR pour Calligraphie Arabe

## 🎯 Vue d'ensemble

Ce guide accompagne les notebooks 05 (Kraken) et 06 (EasyOCR) pour le fine-tuning de modèles OCR sur la calligraphie arabe.

### ✅ Ce qui a été créé

1. **Notebook 05_Kraken_OCR_Training.ipynb** - Fine-tuning Kraken
2. **Notebook 06_EasyOCR_Training.ipynb** - Évaluation EasyOCR
3. **Ce guide** - Instructions détaillées

---

## 📁 Structure du Projet

```
Google Drive:
├── annotations.txt                    # Annotations (maghribi, kufi, naskh)
├── dataset/
│   ├── maghribi/                     # Images maghribi
│   ├── kufi/                         # Images kufi
│   └── naskh/                        # Images naskh
├── kraken_output/                    # Résultats Kraken
│   ├── kraken_base.mlmodel          # Modèle sans preprocessing
│   ├── kraken_preprocessed.mlmodel  # Modèle avec preprocessing
│   ├── comparison_kraken.csv        # Comparaison performances
│   └── *.png                        # Visualisations
└── easyocr_output/                   # Résultats EasyOCR
    ├── comparison_easyocr.csv       # Performances EasyOCR
    ├── comparison_all_models.csv    # Comparaison Kraken vs EasyOCR
    └── *.png                        # Visualisations
```

---

## 📝 Format des Annotations

### Format Attendu

Le fichier `annotations.txt` peut utiliser deux formats :

**Format 1 : Tab-separated**
```
/path/to/image.jpg	النص العربي المكتوب في الصورة
```

**Format 2 : Pipe-separated avec style**
```
maghribi|0001.jpg|النص العربي
kufi|0002.jpg|النص العربي
```

### Exemple de Validation

Les notebooks vérifient automatiquement :
- ✅ Existence des fichiers image
- ✅ Styles supportés (maghribi, kufi, naskh)
- ✅ Format correct des annotations
- ❌ Suppression des annotations avec images manquantes

---

## 🔬 Notebook 05 : Kraken Fine-tuning

### Fonctionnalités Principales

#### 1. Analyse des Annotations
```python
# Chargement et statistiques
- Nombre total d'annotations
- Distribution par style
- Longueur moyenne du texte
- Analyse des caractères
```

#### 2. Nettoyage du Dataset
```python
# Vérification automatique
- Images existantes vs manquantes
- Création dataset nettoyé
- Rapport de nettoyage
```

#### 3. Préparation Deux Versions

**Version A : Sans Preprocessing**
- Images originales copiées telles quelles
- Pour tester performance baseline

**Version B : Avec Preprocessing**
- Débruitage (fastNlMeansDenoising)
- Amélioration contraste (CLAHE)
- Binarisation adaptative
- Pour tester si preprocessing améliore OCR

#### 4. Format Kraken
```
# Fichiers créés automatiquement
- image1.jpg
- image1.gt.txt          # Ground truth
- image2.jpg
- image2.gt.txt
- train.txt              # Liste images train
- val.txt                # Liste images validation
```

#### 5. Entraînement
```bash
ketos train \
  --output model.mlmodel \
  --epochs 50 \
  --lag 10 \
  --device cuda \
  --augment \
  -t train.txt \
  -e val.txt
```

**Paramètres optimisés :**
- Epochs : 50 (avec early stopping)
- Lag : 10 (patience)
- Augmentation : Activée
- Optimizer : Adam
- Learning rate : 0.0003

#### 6. Évaluation
- CER (Character Error Rate)
- WER (Word Error Rate)
- Comparaison preprocessing vs base
- Visualisations

### Résultats Attendus

| Modèle | CER Attendu | WER Attendu |
|--------|-------------|-------------|
| **Base** | 10-20% | 15-25% |
| **Preprocessing** | 8-18% | 12-23% |

---

## 📊 Notebook 06 : EasyOCR Évaluation

### Fonctionnalités Principales

#### 1. Baseline Pré-entraîné
```python
# Test modèle arabe pré-entraîné
reader = easyocr.Reader(['ar'], gpu=True)
```

#### 2. Évaluation Comparative
- **Sans preprocessing** : Images originales
- **Avec preprocessing** : Images améliorées
- Calcul CER/WER automatique
- Analyse des erreurs

#### 3. Configurations Avancées
```python
# Tester différents paramètres
configs = [
    {'min_size': 10, 'text_threshold': 0.6},
    {'low_text': 0.3},
    # etc.
]
```

#### 4. Analyse des Erreurs
- Top 10 pires erreurs
- Erreurs par style
- Visualisation exemples
- Distance Levenshtein

#### 5. Comparaison Kraken vs EasyOCR
- Tableau comparatif complet
- Graphiques de performance
- Identification du meilleur modèle

### ⚠️ Note sur Fine-tuning EasyOCR

EasyOCR ne propose **pas de fine-tuning simple** comme Kraken.

**Pour fine-tuner EasyOCR (avancé) :**
1. Cloner repo GitHub
2. Dataset format LMDB
3. Configuration YAML personnalisée
4. Scripts d'entraînement custom

**Recommandation** : Utiliser Kraken pour le fine-tuning.

---

## 🔧 Instructions d'Utilisation

### Prérequis

1. **Google Colab avec GPU T4**
2. **Fichier annotations.txt** dans Drive
3. **Dataset d'images** organisé par style

### Étape par Étape

#### Étape 1 : Préparer les Données

1. Uploader `annotations.txt` vers Drive
2. Vérifier format :
   ```
   style|image|text
   ou
   image\ttext
   ```
3. Organiser images par style dans `dataset/`

#### Étape 2 : Exécuter Notebook Kraken

```python
# 1. Ouvrir 05_Kraken_OCR_Training.ipynb dans Colab
# 2. Vérifier les paths :
ANNOTATIONS_PATH = '/content/drive/MyDrive/annotations.txt'
DATASET_PATH = '/content/drive/MyDrive/dataset'

# 3. Exécuter toutes les cellules
# 4. Attendre fin d'entraînement (~30-60 min)
```

**Résultats :**
- Modèles entraînés (`.mlmodel`)
- Rapports d'évaluation
- Visualisations

#### Étape 3 : Exécuter Notebook EasyOCR

```python
# 1. Ouvrir 06_EasyOCR_Training.ipynb
# 2. Même paths que Kraken
# 3. Exécuter toutes les cellules
# 4. Comparaison automatique avec Kraken
```

**Résultats :**
- Performance EasyOCR baseline
- Comparaison complète
- Identification meilleur modèle

---

## 📊 Métriques et Interprétation

### Character Error Rate (CER)

**Définition** : Pourcentage de caractères incorrects

```
CER = (insertions + suppressions + substitutions) / total_caractères
```

**Interprétation :**
- **< 5%** : Excellent
- **5-10%** : Très bon
- **10-15%** : Bon
- **15-20%** : Acceptable
- **> 20%** : Nécessite amélioration

### Word Error Rate (WER)

**Définition** : Pourcentage de mots incorrects

```
WER = (insertions + suppressions + substitutions) / total_mots
```

**Interprétation :**
- **< 10%** : Excellent
- **10-15%** : Très bon
- **15-20%** : Bon
- **20-30%** : Acceptable
- **> 30%** : Nécessite amélioration

### Impact du Preprocessing

**Amélioration attendue :**
- CER : -2% à -5%
- WER : -3% à -7%

**Si dégradation :**
- Preprocessing trop agressif
- Perte de détails calligraphiques
- Tester paramètres plus doux

---

## 🎯 Optimisation des Performances

### Si CER > 15%

**Actions recommandées :**

1. **Augmenter le dataset**
   ```
   Objectif : 1000+ images annotées par style
   Actuel : ~200-300 par style
   ```

2. **Améliorer les annotations**
   - Vérifier qualité
   - Corriger erreurs
   - Cohérence transcription

3. **Ajuster preprocessing**
   ```python
   # Tester paramètres CLAHE
   clahe = cv2.createCLAHE(
       clipLimit=1.5,  # Au lieu de 2.0
       tileGridSize=(16,16)  # Au lieu de (8,8)
   )
   ```

4. **Fine-tuner depuis modèle arabe**
   ```bash
   # Partir d'un modèle arabe existant
   ketos train -i arabic_model.mlmodel ...
   ```

5. **Augmentation de données**
   ```python
   # Rotation, scaling, noise, etc.
   # Pour générer plus d'exemples
   ```

### Si Preprocessing Dégrade

**Désactiver ou adoucir :**

```python
# Preprocessing minimal
def preprocess_light(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Juste normalisation
    normalized = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX)
    return normalized
```

---

## 🔍 Analyse des Erreurs

### Types d'Erreurs Communes

1. **Confusion de caractères similaires**
   ```
   Example: ن ↔ ي
             ح ↔ خ ↔ ج
   ```

2. **Diacritiques manquants/incorrects**
   ```
   Example: با ↔ بَا ↔ بِا
   ```

3. **Liaisons incorrectes**
   ```
   Example: كتاب ↔ ك تاب
   ```

4. **Styles cursifs difficiles**
   - Maghribi : arrondis
   - Kufi : géométrique (plus facile)
   - Naskh : standard

### Utiliser l'Analyse d'Erreurs

```python
# Notebook génère automatiquement :
- Top 10 erreurs
- Erreurs par style
- Visualisations

# Pour améliorer :
1. Identifier patterns
2. Annoter plus d'exemples similaires
3. Ajuster preprocessing spécifique
```

---

## 📈 Comparaison Kraken vs EasyOCR

### Avantages Kraken

✅ **Fine-tuning simple**
- Un seul command `ketos train`
- Format GT files simple
- Documentation claire

✅ **Optimisé pour documents historiques**
- Conçu pour calligraphie
- Gestion bonne des styles variés

✅ **Contrôle complet**
- Tous paramètres ajustables
- Augmentation intégrée
- Early stopping

### Avantages EasyOCR

✅ **Facile à utiliser**
- API simple
- Modèles pré-entraînés

✅ **Performance baseline élevée**
- Bon sur texte moderne
- Multi-langues

❌ **Fine-tuning complexe**
- Nécessite repo complet
- Format LMDB
- Configuration avancée

### Recommandation

**Pour calligraphie arabe** :
→ **Utiliser Kraken** pour fine-tuning
→ EasyOCR comme baseline de comparaison

---

## 💡 Tips et Astuces

### 1. Annotation Efficace

```python
# Utiliser pré-annotation avec EasyOCR
reader = easyocr.Reader(['ar'])
suggestion = reader.readtext(image)
# Corriger au lieu de tout taper
```

### 2. Validation Qualité

```python
# Vérifier annotations régulièrement
# Sample random 10% et valider manuellement
import random
sample = df.sample(frac=0.1)
# Vérifier cohérence
```

### 3. Preprocessing par Style

```python
# Adapter preprocessing selon le style
if style == 'kufi':
    # Moins de lissage (préserver angles)
    preprocess_minimal(img)
elif style == 'maghribi':
    # Plus de lissage (arrondis)
    preprocess_smooth(img)
```

### 4. Augmentation Ciblée

```python
# Pour Kraken, augmentation intégrée
# Mais peut aussi pré-générer :
- Rotation ±5°
- Scaling 90-110%
- Noise gaussien léger
```

### 5. Monitoring Training

```bash
# Kraken affiche progress
# Surveiller :
- Validation accuracy croissante
- Loss décroissante
- Early stopping si plateau
```

---

## 🐛 Troubleshooting

### Problème : Images non trouvées

**Solution :**
```python
# Vérifier paths absolus/relatifs
# Notebook gère automatiquement, mais vérifier :
print(df_valid['image_path'].head())
# Doit pointer vers images existantes
```

### Problème : CER très élevé (>50%)

**Causes possibles :**
1. Annotations incorrectes
2. Images de mauvaise qualité
3. Styles trop différents mélangés
4. Preprocessing trop agressif

**Solutions :**
```python
# 1. Vérifier 10 annotations manuellement
# 2. Filtrer images basse résolution
df_valid = df_valid[df_valid['width'] > 200]
# 3. Entraîner modèle par style
# 4. Désactiver preprocessing
```

### Problème : GPU Out of Memory

**Solution :**
```python
# Réduire batch size (si applicable)
# ou
# Redémarrer runtime Colab
Runtime → Restart runtime
```

### Problème : Kraken training très lent

**Solutions :**
```bash
# 1. Vérifier GPU utilisé
--device cuda  # Pas cpu!

# 2. Réduire epochs pour test rapide
--epochs 10

# 3. Utiliser moins d'images pour debug
# Prendre subset du dataset
```

---

## 📚 Ressources Supplémentaires

### Documentation Officielle

- **Kraken** : https://kraken.re/
- **EasyOCR** : https://github.com/JaidedAI/EasyOCR
- **OpenCV** : https://docs.opencv.org/

### Tutoriels

- [Kraken Training Guide](https://kraken.re/master/ketos.html)
- [Arabic OCR Challenges](https://arxiv.org/abs/2107.08243)
- [Preprocessing for OCR](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html)

### Datasets Arabiques

- [Arabic Handwriting Dataset](https://www.kaggle.com/datasets)
- [Historical Arabic Documents](https://zenodo.org/)

---

## ✅ Checklist de Validation

### Avant Entraînement
- [ ] Annotations au bon format
- [ ] Toutes images accessibles
- [ ] Styles bien séparés
- [ ] GPU Colab activé
- [ ] Paths Drive corrects

### Pendant Entraînement
- [ ] Loss décroît
- [ ] Validation accuracy croît
- [ ] Pas d'erreurs GPU
- [ ] Logs sauvegardés

### Après Entraînement
- [ ] CER < 20% (objectif)
- [ ] WER < 25% (objectif)
- [ ] Modèles sauvegardés
- [ ] Visualisations générées
- [ ] Comparaison documentée

---

## 🎯 Prochaines Étapes

### Court Terme
1. ✅ Exécuter les 2 notebooks
2. ✅ Analyser résultats
3. ✅ Identifier meilleur modèle
4. ⏳ Optimiser si nécessaire

### Moyen Terme
1. Augmenter dataset (500+ images/style)
2. Fine-tuner modèles optimisés
3. Tester sur nouvelles images
4. Intégrer dans pipeline

### Long Terme
1. Déployer modèle en production
2. API REST pour OCR
3. Interface web utilisateur
4. Amélioration continue

---

## 📞 Support

Pour questions ou problèmes :

1. **Vérifier ce guide** en premier
2. **Consulter logs** des notebooks
3. **Documentation officielle** Kraken/EasyOCR
4. **Issues GitHub** du projet

---

## 📝 Changelog

**Version 1.0** (Octobre 2025)
- Création notebooks Kraken et EasyOCR
- Guide complet de fine-tuning
- Preprocessing comparatif
- Analyse erreurs automatique

---

**Bonne chance avec votre fine-tuning OCR ! 🚀**

Pour toute question, référez-vous à ce guide ou consultez les notebooks détaillés.
