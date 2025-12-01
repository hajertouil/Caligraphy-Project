# Arabic Calligraphy AI — Classification, OCR et Analyse sémantique

Ce dépôt regroupe les données et notebooks pour classifier des styles de calligraphie arabe et préparer un fine-tuning OCR afin d’extraire le texte (4 styles : kufi, rekaa, maghribi, naskh), puis analyser le contenu avec des outils NLP.

- Objectifs principaux
  - Reconnaître le style calligraphique via un CNN (classification d’images)
  - Extraire le texte (OCR) et l’analyser sémantiquement
  - Outiller l’annotation et la préparation des données pour le fine-tuning OCR
  - Comparer brièvement les solutions OCR/vision existantes


## Structure du dépôt

- Datasets (images par style, ~180–195 images/classe)
  - `diwani/` (~190)
  - `kufi/` (~185)
  - `maghribi/` (~180)
  - `mohakek/` (~190)
  - `naskh/` (~190)
  - `parsi/` (~180)
  - `rekaa/` (~185)
  - `squar-kufic/` (~190)
  - `thuluth/` (~195)
- Notebooks
  - `Notebooks/01_EDA_Analysis.ipynb` — Exploration et diagnostics dataset
  - `Notebooks/02_Classification_Final.ipynb` — Classification des styles (EfficientNetB5)
  - `Notebooks/03_DIAGNOSTIC_Dataset_Problem.ipynb` — Analyses complémentaires sur la qualité des données
  - `Notebooks/04_Annotation_OCR.ipynb` — Outil d’annotation OCR (texte libre + suggestions EasyOCR)


## Environnement et installation

- Python >= 3.10 recommandé.
- Installation minimale (local/Jupyter) :

```bash
pip install --upgrade pip
pip install tensorflow==2.13.1 albumentations opencv-python-headless scikit-learn seaborn matplotlib pandas numpy ipywidgets pillow easyocr python-Levenshtein tqdm
```

Sous Google Colab, les notebooks montent le `Drive` : adaptez `DATASET_PATH`/`OUTPUT_PATH` si vous travaillez localement.


## Flux de travail

1) EDA et diagnostic des données
- Ouvrir `Notebooks/01_EDA_Analysis.ipynb`
- Vérifier la distribution par styles, dimensions d’images, formats, éventuelles anomalies

2) Classification des styles
- Ouvrir `Notebooks/02_Classification_Final.ipynb`
- Points clés (extraits du notebook) :
  - Modèle : `EfficientNetB5` (ImageNet, `include_top=False`)
  - Taille d’entrée : `IMG_SIZE = 512`
  - Batch : `BATCH_SIZE = 8`
  - Époques : `EPOCHS = 50`
  - Optimiseur : `Adam(learning_rate=3e-4)` puis fine-tuning avec LR réduit (`/20`)
  - Split : `train/val/test = 70/15/15` (stratifié)
  - Perte/metrics : `CategoricalCrossentropy`, `accuracy`, `TopKCategoricalAccuracy(k=3)`
  - Augmentations : `A.HorizontalFlip(0.2)`, `A.RandomBrightnessContrast(0.2)` + `LongestMaxSize` et `PadIfNeeded` sur fond blanc (512×512)
  - Regularisation : `Dropout`, `L2`, pondération de classes (`compute_class_weight`)
  - Callbacks : `ModelCheckpoint(.../best_512.h5)`, `EarlyStopping(patience=10, monitor='val_accuracy')`, `ReduceLROnPlateau(0.5)`
  - Fine-tuning : dégel progressif (~5 % des dernières couches)
- Sorties : rapport de classification, matrice de confusion et modèle sauvegardé dans `OUTPUT_PATH`.

3) Annotation OCR (préparation du fine-tuning)
- Ouvrir `Notebooks/04_Annotation_OCR.ipynb`
- Fonctionnement :
  - UI `ipywidgets` pour saisir le texte de l’image courante, avec suggestion EasyOCR
  - Format de sortie : un fichier texte (par défaut Colab : `/content/drive/MyDrive/annotations.txt`)
  - Schéma d’annotation (1 ligne/échantillon) :

```text
relative/path/to/image.jpg\tTexte arabe transcrit
```

  - Exemple :

```text
kufi/0001.jpg\tبسم الله الرحمن الرحيم
rekaa/0129.jpg\tالحمد لله رب العالمين
```

- Conseil : ciblez d’abord les 4 styles à fine-tuner (`kufi`, `rekaa`, `maghribi`, `naskh`) en filtrant les images correspondantes.

4) Fine-tuning OCR (4 styles : kufi, rekaa, maghribi, naskh)
- Deux options pragmatiques :
  - Kraken (recommandé pour manuscrit/arabe, segmentation de lignes native)
  - EasyOCR (entraîner un modèle de reconnaissance ; support de training plus limité/expérimental)


## Guidage OCR basé sur l’EDA/diagnostic

À partir des sorties de vos notebooks EDA/diagnostique :

- **Taille et équilibre**: 1 685 images, 9 styles, ≈180–195/images/style, split 70/15/15 (1179/253/253) — dataset globalement bien équilibré (≈92.3%).
- **Propriétés d’image clés**: largeur moyenne ≈349 px, hauteur moyenne ≈122 px, ratio moyen ≈3.16 (longues bandes horizontales fréquentes), ≈35–36% d’images en niveaux de gris.
- **Anomalies pertinentes pour l’OCR**:
  - 876 images « très petites » (<100 px de hauteur)
  - 767 ratios extrêmes (<0.3 ou >3.0)
  - 601 images non‑RGB

Ces constats orientent le pipeline OCR :

- **Cibler 4 styles clairs et variés**: `kufi`, `rekaa`, `maghribi`, `naskh` (comme prévu) pour maximiser la qualité d’apprentissage initiale.
- **Normalisation couleur**: convertir toutes les images en niveaux de gris pour réduire la variance liée à la couleur (utile vu la mixité RGB/L), sauf besoin stylistique spécifique.
- **Redressement/binarisation**: appliquer deskew (Hough/Proj. profile), binarisation (Otsu, Sauvola), légère ouverture/fermeture morphologique.
- **Gestion du ratio**: normaliser à **hauteur fixe** (OCR ligne) de 48–64 px, conserver la largeur (redimensionnement proportionnel) puis **letterbox** (padding) à largeur multiple de 16 avec fond blanc.
- **Filtrage qualité**: écarter (ou traiter spécifiquement) les cas trop petits/bruités; si hauteur <48 px → upsample prudente + débruitage, ou regénérer à partir d’une version source.
- **Segmentation**: viser des échantillons « ligne‑level ». Si images multi‑lignes, segmenter avant entraînement (Kraken sait segmenter et entraîner sur PAGE‑XML).
- **Splits OCR**: 80/10/10 (ou 90/10 si peu de données) par style, avec contrôle de fuite (même source ne doit pas se retrouver sur train et test).
- **Text normalization**: définir une convention (diacritiques, tatweel، variantes d’alif/ya) et l’appliquer partout.

Exemple de filtre simple pour préparer un corpus OCR 4‑styles à partir d’un fichier `annotations.txt` (format `path\ttexte`) en excluant images trop petites et ratios extrêmes :

```python
import cv2, os

TARGET_STYLES = {"kufi", "rekaa", "maghribi", "naskh"}

def image_ok(path, min_h=48, min_ratio=0.3, max_ratio=10.0):
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return False
    h, w = img.shape[:2]
    if h < min_h:
        return False
    ratio = w / max(h, 1)
    return (min_ratio <= ratio <= max_ratio)

lines = []
with open("annotations.txt", "r", encoding="utf-8") as f:
    for l in f:
        if "\t" not in l:
            continue
        rel, text = l.rstrip("\n").split("\t", 1)
        style = rel.split("/", 1)[0]
        if style in TARGET_STYLES and image_ok(rel):
            lines.append(f"{rel}\t{text}")

open("ocr_train.txt", "w", encoding="utf-8").write("\n".join(lines))
```

Conseils d’échantillonnage pour le départ (par style) : viser 500–1 000 lignes de bonne qualité, propres et bien centrées, avec diversité de mots, ligatures et diacritiques.


## Fine-tuning OCR — Kraken (recommandé)

- Installation (CPU) :

```bash
pip install kraken
```

- Si GPU : `pip install 'kraken[cuda]'` (selon votre environnement CUDA).

- Données requises (ligne-level de préférence) :
  - Des images avec leurs lignes segmentées et transcrites (PAGE-XML/ALTO)
  - À partir de vos annotations (image → texte), visez d’abord des images à une seule ligne ou segmentez en lignes.

- Pipeline minimal :
  1. Segmentation de lignes (si nécessaire) :

```bash
kraken -i input.jpg segment -o input.xml
```

  2. Associer à chaque ligne sa transcription (édition des XML ou outil d’annotation compatible PAGE-XML)
  3. Entraînement (ex.) :

```bash
ketos train -o models/kraken_arabic.mlmodel -f page ground_truth/*.xml
```

  4. Évaluation :

```bash
ketos test -m models/kraken_arabic.mlmodel test_ground_truth/*.xml
```

  5. Inférence :

```bash
kraken -i new.jpg binarize segment ocr -m models/kraken_arabic.mlmodel -o new.txt
```

- Conseils spécifiques :
  - Normalisation texte : décider si vous conservez diacritiques et tatweel; rester cohérent sur tout le corpus
  - Un modèle par style vs. un modèle multi-styles avec token « style » en préfixe : à tester selon vos données
  - Démarrer par un modèle pré-entraîné arabe (si disponible) peut accélérer la convergence


## Fine-tuning OCR — EasyOCR (option)

- EasyOCR supporte la reconnaissance arabe et peut fournir des suggestions d’annotation (déjà intégré dans le notebook 04).
- L’entraînement custom d’EasyOCR est possible mais moins documenté/stable que Kraken. Références : repo officiel `https://github.com/JaidedAI/EasyOCR` (section training).
- Données attendues (reconnaissance) : paires image ↔ transcription (idéalement ligne-level). À partir de `annotations.txt`, générez des splits :

```python
import random, os
styles = {"kufi", "rekaa", "maghribi", "naskh"}
with open("annotations.txt", "r", encoding="utf-8") as f:
    lines = [l.strip() for l in f if "\t" in l]
lines = [l for l in lines if l.split("\t", 1)[0].split("/",1)[0] in styles]
random.shuffle(lines)
cut = int(0.9*len(lines))
open("train.txt", "w", encoding="utf-8").write("\n".join(lines[:cut]))
open("val.txt", "w", encoding="utf-8").write("\n".join(lines[cut:]))
```

- Stratégie : commencer par un seul style (ex. `naskh`), valider, puis étendre aux 4.


## Intégration NLP (analyse sémantique)

- Après OCR, vous pouvez analyser le texte avec un LLM (ex. détection de versets, proverbes, entités, dialecte, qualité d’OCR).
- Exemple minimal (pseudo-code) :

```python
# Extraire texte via OCR puis appeler votre API LLM (OpenAI ou autre)
text = ocr_result
analysis_prompt = f"Analyse morpho-syntaxique et sémantique du texte: {text}"
# Envoyez vers votre client LLM et récupérez la réponse
```

- Bonnes pratiques : nettoyer le texte (normalisation Unicode, suppression des espaces superflus), préciser la tâche (glossaire, translittération, clé de thème), journaliser les prompts/réponses pour reproductibilité.


## Étude comparative succincte (outils vision/OCR)

- OpenCV : prétraitements (binarisation, débruitage, morphological ops). Utile en amont de l’OCR.
- Tesseract OCR : correct sur imprimé propre; entraînement complexe pour calligraphies artistiques.
- EasyOCR : prêt à l’emploi, arabe supporté, training custom possible mais plus limité.
- MMOCR/PaddleOCR : pipelines entraînables complets (détection+reconnaissance), riches en modèles SOTA.
- Kraken : très adapté au manuscrit et aux scripts complexes (dont arabe), segmentation de lignes intégrée, training simple avec PAGE-XML.


## Remarques et recommandations sur les notebooks

- 01_EDA_Analysis
  - Bien : distribution par styles, statistiques d’images, splits stratifiés.
  - À considérer : détecter doublons/outliers (ex. perceptual hashing), standardiser `DATASET_PATH` pour usage local/Colab.
  - Prétraitements utiles pour OCR : binarisation, deskew, normalisation contraste.

- 02_Classification_Final
  - Pipelines solides (EfficientNetB5 512², augmentations légères, class weights, early stopping).
  - Observé : forte confusion entre styles proches; l’idée de réduire à 4 styles pour l’OCR est pertinente.
  - Suggestions :
    - Ajouter `label smoothing` (p.ex. 0.1) et/ou MixUp/CutMix pour mieux séparer les styles voisins
    - Tenter `EfficientNetV2`/`ConvNeXt`/`ViT` + `tta` en inférence
    - Exporter un `class_index.json` et un script d’inférence rapide
    - Tester un modèle binaire/ablatif (ex. `diwani` vs `squar-kufic`) pour isoler l’impact preprocessing vs nombre de classes, comme suggéré par le notebook 03

- 03_DIAGNOSTIC_Dataset_Problem
  - Utile pour contrôler tailles/formats et propriétés d’images.
  - À compléter : détection de doublons (pHash), images corrompues, et normalisation systématique avant OCR.
  - Constats clés alignés EDA : mixte RGB/Grayscale, ratios très allongés, petites hauteurs fréquentes. Ces points doivent guider le choix « ligne‑level + hauteur fixe » pour l’OCR.

- 04_Annotation_OCR
  - UI simple et efficace, suggestions EasyOCR utiles.
  - Format d’annotation clair (`path\ttexte`). Conserver une convention de normalisation (diacritiques, tatweel, variantes d’alif) et la documenter.
  - Pour le fine-tuning Kraken : viser des images mono-ligne ou segmenter en lignes, puis générer du PAGE-XML.


## Prochaines étapes recommandées

- Finaliser l’annotation pour les 4 styles (`kufi`, `rekaa`, `maghribi`, `naskh`), viser d’abord ~500–1 000 lignes/stylé si possible
- Préparer une version « ligne-level » du dataset (segmentation) pour Kraken
- Entraîner un premier modèle Kraken par style (baseline), puis comparer à un modèle multi-styles
- Mesurer : CER/WER par style et global, ablations (prétraitement, normalisation, diacritiques)
- Intégrer un court pipeline d’analyse NLP post-OCR (morphologie, lemmatisation, sémantique)


## Licence et crédits

- Données images : selon sources d’origine (à préciser si nécessaire)
- Code notebooks : usage académique/recherche
- Outils tiers : respectez leurs licences (TensorFlow, Albumentations, EasyOCR, Kraken, etc.)
