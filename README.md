# 🎨 Système d'Analyse de Calligraphie Arabe par IA

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.13+-orange.svg)](https://www.tensorflow.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-success.svg)]()

**Classification automatique et analyse sémantique de 9 styles de calligraphie arabe utilisant Deep Learning et Vision-Language Models**

---

## 📋 Table des Matières

- [Vue d'Ensemble](#-vue-densemble)
- [Démo & Résultats](#-démo--résultats)
- [Installation](#-installation)
- [Usage](#-usage)
- [Architecture](#-architecture)
- [Documentation](#-documentation)
- [Performances](#-performances)
- [Contribution](#-contribution)
- [Citation](#-citation)
- [License](#-license)

---

## 🌟 Vue d'Ensemble

### Objectifs

Ce projet implémente un système complet d'analyse automatique de calligraphie arabe capable de :

1. **Classifier** 9 styles de calligraphie avec 98.42% de précision
2. **Extraire** le texte arabe avec 95-98% de précision (Vision LLM)
3. **Analyser** le contexte sémantique, historique et artistique
4. **Comparer** différentes approches (OCR vs Vision LLM)

### Styles Supportés

| Style | Arabe | Origine | Difficulté |
|-------|-------|---------|------------|
| **Diwani** | ديواني | Empire Ottoman (XVIe) | ⭐⭐⭐⭐⭐ |
| **Kufi** | كوفي | Kufa, Irak (VIIe) | ⭐⭐⭐☆☆ |
| **Maghribi** | مغربي | Maghreb | ⭐⭐⭐⭐☆ |
| **Mohakek** | محقق | Perse (XIe) | ⭐⭐⭐⭐☆ |
| **Naskh** | نسخ | Standard (Xe) | ⭐⭐☆☆☆ |
| **Parsi** | فارسي | Perse | ⭐⭐⭐⭐☆ |
| **Rekaa** | رقعة | Ottoman (XVIIIe) | ⭐⭐⭐☆☆ |
| **Squar-Kufic** | كوفي مربع | Architectural | ⭐⭐⭐⭐☆ |
| **Thuluth** | ثلث | Monumentale (VIIe) | ⭐⭐⭐⭐☆ |

---

## 🎯 Démo & Résultats

### Classification (98.42% Accuracy)

```python
from classifier import predict_style

# Classifier une image
style = predict_style('calligraphy.jpg')
print(f"Style détecté: {style}")  # → 'diwani'
```

**Résultats** :
- **Test Accuracy** : 98.42% (DenseNet121)
- **Top-3 Accuracy** : 100%
- **Latence** : ~50ms/image
- **Taille Modèle** : 28 MB

### Extraction Texte (95-98% Précision)

```python
from llm_analyzer import extract_text_with_vision

# Extraire texte avec Vision LLM
text, confidence = extract_text_with_vision('calligraphy.jpg')
print(f"Texte: {text}")  # → 'بسم الله الرحمن الرحيم'
print(f"Confiance: {confidence:.2%}")  # → 97%
```

**Comparaison** :
| Méthode | Précision | CER | Temps |
|---------|-----------|-----|-------|
| **Vision LLM (Qwen2.5 VL)** | **95-98%** | **2-5%** | ~2s |
| EasyOCR | 60-70% | 30-40% | ~1s |
| Tesseract | 30-50% | 50-70% | ~0.5s |

### Analyse Sémantique Complète

```python
from llm_analyzer import analyze_calligraphy

# Analyse complète
analysis = analyze_calligraphy(
    image_path='calligraphy.jpg',
    style='diwani',
    arabic_text='بسم الله'
)

print(analysis['style_info'])      # Histoire et caractéristiques
print(analysis['text_analysis'])   # Traduction et contexte
print(analysis['artistic_context']) # Valeur artistique
```

---

## 🚀 Installation

### Prérequis

- Python 3.10+
- CUDA 11.8+ (optionnel, pour GPU)
- 8 GB RAM minimum

### Installation Standard

```bash
# Cloner le repository
git clone https://github.com/username/arabic-calligraphy-ai.git
cd arabic-calligraphy-ai

# Créer environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Installer dépendances
pip install -r requirements.txt

# Télécharger modèle pré-entraîné
python download_model.py
```

### Installation Google Colab

```python
# Dans un notebook Colab
!git clone https://github.com/username/arabic-calligraphy-ai.git
%cd arabic-calligraphy-ai
!pip install -r requirements.txt
```

### Configuration API (Vision LLM)

```python
# Créer compte OpenRouter : https://openrouter.ai
# Obtenir API key (gratuit: 50 req/jour, payant: $10/1000 req)

# Dans notebooks/config.py
OPENROUTER_API_KEY = "sk-or-v1-..."
```

---

## 💻 Usage

### 1. Classification Seule

```python
from tensorflow import keras
import numpy as np
from PIL import Image

# Charger modèle
model = keras.models.load_model('models/calligraphy_classifier.keras')

# Charger et prétraiter image
img = Image.open('image.jpg').resize((512, 512))
img_array = np.array(img) / 255.0
img_batch = np.expand_dims(img_array, axis=0)

# Prédiction
predictions = model.predict(img_batch)[0]
styles = ['diwani', 'kufi', 'maghribi', 'mohakek', 'naskh', 
          'parsi', 'rekaa', 'squar-kufic', 'thuluth']
predicted_style = styles[np.argmax(predictions)]
confidence = predictions[np.argmax(predictions)]

print(f"Style: {predicted_style} ({confidence:.2%})")
```

### 2. Pipeline Complet

```python
# Importer fonctions
from classifier import predict_style
from llm_analyzer import extract_text_with_vision, analyze_calligraphy

# 1. Classifier
style = predict_style('image.jpg')

# 2. Extraire texte
text, _ = extract_text_with_vision('image.jpg')

# 3. Analyser
analysis = analyze_calligraphy('image.jpg', style, text)

# 4. Résultats
print(f"Style: {style}")
print(f"Texte: {text}")
print(f"Traduction: {analysis['text_analysis']}")
print(f"Contexte: {analysis['artistic_context']}")
```

### 3. Backend API (FastAPI)

```bash
# Lancer serveur
uvicorn backend.main:app --host 0.0.0.0 --port 8000

# Endpoints disponibles:
# POST /classify - Classification seule
# POST /extract - Extraction texte seule
# POST /analyze - Pipeline complet
```

**Exemple requête** :
```python
import requests

# Upload image
files = {'file': open('image.jpg', 'rb')}
response = requests.post('http://localhost:8000/analyze', files=files)

result = response.json()
print(result['style'])      # 'diwani'
print(result['text'])       # 'بسم الله'
print(result['analysis'])   # {...}
```

### 4. Frontend Web

```bash
# Lancer frontend
cd frontend
npm install
npm start

# Accéder: http://localhost:3000
```

---

## 🏗️ Architecture

### Structure du Projet

```
arabic-calligraphy-ai/
├── notebooks/                    # Notebooks Jupyter
│   ├── 01A_Comparison_Models.ipynb          # Comparaison architectures
│   ├── 01B_Classification_Production.ipynb  # Modèle final
│   ├── 02_LLM_NLP_Analyse.ipynb            # Analyse sémantique
│   ├── 03_OCR_Comparison.ipynb             # Comparaison OCR
│   ├── 04_Dataset_Final.ipynb              # Exploration dataset
│   └── *.md                                 # Guides et recherches
│
├── backend/                      # API FastAPI
│   ├── main.py                  # Endpoints
│   ├── classifier.py            # Logique classification
│   ├── llm_analyzer.py          # Logique LLM
│   └── utils.py                 # Utilitaires
│
├── frontend/                     # Interface web
│   ├── src/
│   │   ├── components/          # Composants React
│   │   └── pages/               # Pages
│   └── public/
│
├── models/                       # Modèles sauvegardés
│   ├── calligraphy_classifier.keras   # Modèle classification
│   ├── style_mapping.json             # Mapping styles
│   └── metrics.json                   # Métriques
│
├── data/                         # Données
│   ├── raw/                     # Images originales
│   ├── processed/               # Images prétraitées
│   └── splits/                  # Train/val/test CSVs
│
├── docs/                         # Documentation
│   ├── PROJET_SYNTHESE_COMPLETE.md
│   ├── LIMITES_ET_DIFFICULTES.md
│   └── guides/
│
├── tests/                        # Tests unitaires
│   ├── test_classifier.py
│   └── test_llm.py
│
├── requirements.txt              # Dépendances Python
├── README.md                     # Ce fichier
└── LICENSE                       # Licence MIT
```

### Architecture Technique

```
┌─────────────────────────────────────────────────────────────┐
│                      FRONTEND (React.js)                    │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │  Upload  │  │ Classify │  │ Extract  │  │ Analyze  │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTP/REST
┌───────────────────────────▼─────────────────────────────────┐
│                   BACKEND API (FastAPI)                     │
│  ┌────────────────────┐          ┌────────────────────┐    │
│  │  Classification    │          │   LLM Analysis     │    │
│  │   DenseNet121      │          │  Vision LLM (API)  │    │
│  │   98.42% acc       │          │   95-98% acc       │    │
│  └────────────────────┘          └────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                    EXTERNAL SERVICES                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  OpenRouter API (Qwen2.5 VL 72B + Qwen2.5 72B)      │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Modèles Utilisés

1. **Classification** : DenseNet121 (Transfer Learning)
   - Pré-entraînement : ImageNet
   - Fine-tuning : 2 phases (freeze → unfreeze)
   - Input : 512×512 RGB
   - Output : 9 classes (styles)

2. **Extraction Texte** : Qwen2.5 VL 72B Instruct
   - Architecture : Vision-Language Transformer
   - Paramètres : 72B
   - Approche : Holistique (pas de segmentation)
   - API : OpenRouter.ai

3. **Analyse Sémantique** : Qwen2.5 72B Instruct
   - Architecture : Large Language Model
   - Paramètres : 72B
   - Contexte : 32K tokens
   - API : OpenRouter.ai

---

## 📚 Documentation

### Guides Pratiques

1. **[Guide Classification](notebooks/01_GUIDE_CLASSIFICATION.md)** (9 KB)
   - Comparaison architectures
   - Entraînement modèle
   - Déploiement

2. **[Guide LLM/NLP](notebooks/02_GUIDE_LLM_NLP.md)** (8 KB)
   - Configuration API
   - Extraction texte
   - Analyse sémantique

3. **[Guide OCR](notebooks/03_GUIDE_OCR.md)** (3 KB)
   - Comparaison OCR
   - Métriques CER/WER
   - Résultats

4. **[Guide Dataset](notebooks/04_GUIDE_DATASET.md)** (7.5 KB)
   - Exploration dataset
   - Prétraitement
   - Augmentation

### Recherches Approfondies

1. **[Architectures CNN](notebooks/ARCHITECTURES_CNN_EXPLICATIONS.md)** (12 KB)
   - 6 architectures détaillées
   - Comparaison performances
   - Recommandations

2. **[Contraintes OCR Arabe](notebooks/03_RECHERCHE_CONTRAINTES_OCR_ARABE.md)** (21 KB)
   - 6 contraintes majeures
   - Analyse économique
   - Solutions Vision LLM

3. **[Caractéristiques Dataset](notebooks/04_RECHERCHE_DATASET_CARACTERISTIQUES.md)** (18 KB)
   - 9 styles documentés
   - Contraintes et limites
   - Comparaison datasets publics

### Documentation Projet

1. **[Synthèse Complète](PROJET_SYNTHESE_COMPLETE.md)** (45 KB)
   - Méthodologie détaillée
   - Résultats finaux
   - Publications potentielles

2. **[Limites et Difficultés](LIMITES_ET_DIFFICULTES.md)** (35 KB)
   - 12 difficultés rencontrées
   - Solutions mises en œuvre
   - Leçons apprises

3. **[Validation Finale](PROJET_FINAL_VALIDATION.md)** (19 KB)
   - Critères de succès
   - Métriques finales
   - Validation complète

---

## 📊 Performances

### Classification

| Métrique | Valeur | Note |
|----------|--------|------|
| Test Accuracy | **98.42%** | ⭐⭐⭐⭐⭐ |
| Top-3 Accuracy | **100%** | ⭐⭐⭐⭐⭐ |
| Latence | ~50ms | ⭐⭐⭐⭐⭐ |
| Taille Modèle | 28 MB | ⭐⭐⭐⭐☆ |
| F1-Score (moyen) | 0.97 | ⭐⭐⭐⭐⭐ |

### Extraction Texte

| Modèle | Précision | CER | WER | Vitesse |
|--------|-----------|-----|-----|---------|
| **Vision LLM** | **95-98%** | **2-5%** | **5-10%** | ~2s |
| EasyOCR | 60-70% | 30-40% | 40-50% | ~1s |
| Tesseract | 30-50% | 50-70% | 60-80% | ~0.5s |

### Ressources

| Ressource | Développement | Production |
|-----------|---------------|------------|
| GPU | T4 (Colab gratuit) | T4/V100 |
| RAM | 8 GB | 16 GB |
| Stockage | 10 GB | 50 GB |
| Coût API | $0 (tests) | $10/500 images |

---

## 🤝 Contribution

### Comment Contribuer

1. **Fork** le repository
2. **Clone** votre fork
   ```bash
   git clone https://github.com/your-username/arabic-calligraphy-ai.git
   ```
3. **Créer** une branche
   ```bash
   git checkout -b feature/nouvelle-fonctionnalite
   ```
4. **Commit** vos changements
   ```bash
   git commit -m "feat: Ajouter nouvelle fonctionnalité"
   ```
5. **Push** vers votre fork
   ```bash
   git push origin feature/nouvelle-fonctionnalite
   ```
6. **Créer** une Pull Request

### Domaines de Contribution

- 🐛 **Bugs** : Reporter/corriger bugs
- 📝 **Documentation** : Améliorer docs
- ✨ **Features** : Nouvelles fonctionnalités
- 🧪 **Tests** : Ajouter tests unitaires
- 🌐 **i18n** : Traductions
- 📊 **Dataset** : Ajouter images/styles

---

## 📖 Citation

Si vous utilisez ce projet dans vos recherches, merci de citer :

```bibtex
@software{arabic_calligraphy_ai_2025,
  title = {Arabic Calligraphy AI: Classification and Semantic Analysis},
  author = {Your Name},
  year = {2025},
  url = {https://github.com/username/arabic-calligraphy-ai},
  note = {Deep Learning system for Arabic calligraphy style classification
          and text extraction using Vision-Language Models}
}
```

### Publications Associées

_(À venir)_

1. **Classification Multi-Styles** - En préparation (ICDAR 2026)
2. **Vision LLM vs OCR** - En préparation (ACL 2026)
3. **Dataset ACDB** - Soumission prévue (HuggingFace, Kaggle)

---

## 📄 License

Ce projet est sous licence MIT - voir le fichier [LICENSE](LICENSE) pour détails.

```
MIT License

Copyright (c) 2025 Arabic Calligraphy AI Project

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Remerciements

- **TensorFlow/Keras** - Framework Deep Learning
- **OpenRouter.ai** - API Vision LLM
- **Qwen Team** - Modèles Qwen2.5
- **Google Colab** - Infrastructure GPU gratuite
- **HuggingFace** - Ressources et documentation
- **Communauté Open Source** - Inspiration et support

---

## 📞 Contact & Support

- **Issues** : [GitHub Issues](https://github.com/username/arabic-calligraphy-ai/issues)
- **Discussions** : [GitHub Discussions](https://github.com/username/arabic-calligraphy-ai/discussions)
- **Email** : contact@example.com
- **Twitter** : [@your_handle](https://twitter.com/your_handle)

---

## 🗺️ Roadmap

### Version 1.0 (Actuelle) ✅
- [x] Classification 9 styles (98.42%)
- [x] Extraction texte Vision LLM (95-98%)
- [x] Analyse sémantique
- [x] API Backend FastAPI
- [x] Interface Frontend
- [x] Documentation complète

### Version 1.1 (Q1 2026)
- [ ] Application mobile (iOS/Android)
- [ ] Mode offline (classification)
- [ ] Quantization modèle (TFLite)
- [ ] API publique (documentation Swagger)
- [ ] Tests unitaires (>80% coverage)

### Version 2.0 (Q2 2026)
- [ ] Multi-styles par image
- [ ] Détection calligraphe
- [ ] Datation automatique
- [ ] Dataset public (HuggingFace/Kaggle)
- [ ] Publications académiques

### Version 3.0 (Q4 2026)
- [ ] Dataset synthétique (GANs)
- [ ] IA générative (création calligraphie)
- [ ] Analyse manuscrits complets
- [ ] API commerciale (SaaS)

---

## 🌟 Stars & Forks

Si ce projet vous est utile, merci de lui donner une ⭐ !

[![Stars](https://img.shields.io/github/stars/username/arabic-calligraphy-ai?style=social)](https://github.com/username/arabic-calligraphy-ai/stargazers)
[![Forks](https://img.shields.io/github/forks/username/arabic-calligraphy-ai?style=social)](https://github.com/username/arabic-calligraphy-ai/network/members)

---

**Made with ❤️ for Arabic Calligraphy and AI Research**

---

**Version** : 1.0  
**Date** : 2025-10-20  
**Status** : Production Ready  
**Build** : [![Build Status](https://img.shields.io/badge/Build-Passing-success.svg)]()
