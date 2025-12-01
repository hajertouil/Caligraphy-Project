# 📋 Guide de Création des 4 Notebooks Fonctionnels

## 🎯 Objectif

Créer 4 notebooks `.ipynb` complets et fonctionnels, un par objectif du projet.

---

## 📚 Notebooks à Créer

### Objectif 1: `01_Classification_Complete.ipynb`

**Sources à fusionner** :
- `/workspace/Notebooks/01_EDA_Analysis.ipynb` (EDA)
- `/workspace/Notebooks/02_Classification_Final.ipynb` (EfficientNetB5 - déjà >90%)
- `/workspace/Notebooks/03_DIAGNOSTIC_Dataset_Problem.ipynb` (Diagnostique)

**À ajouter** :
- Comparaison CNN (ResNet50, VGG16, InceptionV3, DenseNet121, MobileNetV2)
- Section comparative avec tableaux et graphiques

**Structure proposée** :
1. Installation & Setup
2. EDA Complète (from 01)
3. Dataset Preparation
4. CNN Architecture Comparison (NEW)
   - EfficientNetB5 (existing)
   - ResNet50 (NEW)
   - VGG16 (NEW)
   - InceptionV3 (NEW)
   - DenseNet121 (NEW)
   - MobileNetV2 (NEW)
5. Training Best Model (EfficientNetB5)
6. Evaluation & Diagnostics (from 03)
7. Results Comparison

---

### Objectif 2: `02_NLP_Semantic_Complete.ipynb`

**API Gratuite à utiliser** : Hugging Face Inference API (gratuit)

**Structure** :
1. Installation (transformers, requests)
2. Setup Hugging Face API (gratuite - no key needed)
3. Load OCR Annotations (603 images)
4. Text Analysis with LLM
   - Model: `facebook/mbart-large-50-many-to-many-mmt` (free translation)
   - Model: `CAMeL-Lab/bert-base-arabic-camelbert-msa` (Arabic NLP)
5. Semantic Analysis
   - Translation (Arabic → English)
   - Text classification (religious/literary/proverb)
   - Named entities
6. Style-Text Analysis
   - Get style from classification model
   - Analyze style-text appropriateness
   - Historical context (from pre-defined database)
7. Results & Visualization

**Code template pour API gratuite** :
```python
from transformers import pipeline

# Translation (gratuit)
translator = pipeline("translation", model="Helsinki-NLP/opus-mt-ar-en")
text_ar = "بسم الله الرحمن الرحيم"
result = translator(text_ar)
print(result[0]['translation_text'])

# Arabic NLP (gratuit)
from transformers import AutoTokenizer, AutoModel
tokenizer = AutoTokenizer.from_pretrained("CAMeL-Lab/bert-base-arabic-camelbert-msa")
model = AutoModel.from_pretrained("CAMeL-Lab/bert-base-arabic-camelbert-msa")
```

---

### Objectif 3: `03_Comparative_Study_Complete.ipynb`

**Sources à fusionner** :
- `/workspace/Notebooks/05_Kraken_OCR_Training.ipynb`
- `/workspace/Notebooks/06_EasyOCR_Training.ipynb`
- `/workspace/Notebooks/08_OCR_FINAL_Baseline_Comparison.ipynb`

**À ajouter** :
- Tesseract OCR (NEW)
- OpenCV preprocessing (NEW)
- Google Cloud Vision API (NEW)
- Comprehensive comparison

**Structure** :
1. Installation & Setup
2. Load Dataset (603 annotations)
3. OCR Engine 1: Tesseract
   ```python
   import pytesseract
   from PIL import Image
   
   # Installation
   !apt-get install tesseract-ocr tesseract-ocr-ara
   
   # Usage
   img = Image.open(image_path)
   text = pytesseract.image_to_string(img, lang='ara', config='--psm 6')
   ```
4. OCR Engine 2: EasyOCR (from existing)
5. OCR Engine 3: Kraken (from existing)
6. Preprocessing: OpenCV (NEW)
   ```python
   import cv2
   from skimage.filters import threshold_sauvola
   
   def preprocess_image(img):
       gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
       denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)
       clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
       enhanced = clahe.apply(denoised)
       thresh = threshold_sauvola(enhanced, window_size=25)
       binary = (enhanced > thresh).astype(np.uint8) * 255
       return binary
   ```
7. OCR Engine 4: Google Cloud Vision (NEW)
   ```python
   from google.cloud import vision
   import os
   
   os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'path/to/credentials.json'
   client = vision.ImageAnnotatorClient()
   
   with open(image_path, 'rb') as f:
       content = f.read()
   image = vision.Image(content=content)
   response = client.document_text_detection(image=image)
   text = response.full_text_annotation.text
   ```
8. Metrics Calculation (CER, WER, Confidence)
9. Comprehensive Comparison
10. Results & Recommendations

---

### Objectif 4: `04_Dataset_Documentation_Complete.ipynb`

**Sources à fusionner** :
- `/workspace/Notebooks/01_EDA_Analysis.ipynb` (EDA parts)
- `/workspace/Notebooks/04_Annotation_OCR.ipynb` (Annotation tool)

**Structure** :
1. Installation & Setup
2. EDA - Classification Dataset
   - Load 1,684 images
   - Distribution analysis
   - Resolution analysis
   - Quality metrics
   - Visualizations
3. EDA - OCR Dataset
   - Load 603 annotations
   - Text length analysis
   - Character frequency
   - Word statistics
4. Image Quality Diagnostics
   - Sharpness (Laplacian variance)
   - Contrast (std deviation)
   - Noise estimation
   - Examples of good/bad quality
5. Preprocessing Techniques
   - Resize strategies
   - Augmentation examples
   - Normalization
6. Annotation Tool (from 04)
7. Dataset Statistics
   - Inter-style similarity
   - Intra-style variance
   - Complexity metrics
8. Metadata Generation
   - Create dataset_metadata.json
9. Usage Examples

---

## 🛠️ Commandes pour Créer les Notebooks

**Option 1: Copier et modifier manuellement** :
```bash
# Objective 1
cp /workspace/Notebooks/02_Classification_Final.ipynb /workspace/notebooks/01_Classification_Complete.ipynb
# Puis éditer pour ajouter CNN comparison

# Objective 2
# Créer de zéro avec template API gratuite

# Objective 3
cp /workspace/Notebooks/08_OCR_FINAL_Baseline_Comparison.ipynb /workspace/notebooks/03_Comparative_Study_Complete.ipynb
# Puis éditer pour ajouter Tesseract, OpenCV, Google Vision

# Objective 4
cp /workspace/Notebooks/01_EDA_Analysis.ipynb /workspace/notebooks/04_Dataset_Documentation_Complete.ipynb
# Puis éditer pour ajouter diagnostics et preprocessing
```

**Option 2: Utiliser les templates ci-dessous et construire cellule par cellule**

---

## 📝 Templates par Notebook

### Template Objectif 1 (Classification)

**Cellule: CNN Comparison** (à ajouter après existing model)
```python
# ========== CNN ARCHITECTURES COMPARISON ==========
print("🔄 Testing multiple CNN architectures...")

architectures = {
    'EfficientNetB5': EfficientNetB5,
    'ResNet50': tf.keras.applications.ResNet50,
    'VGG16': tf.keras.applications.VGG16,
    'InceptionV3': tf.keras.applications.InceptionV3,
    'DenseNet121': tf.keras.applications.DenseNet121,
    'MobileNetV2': tf.keras.applications.MobileNetV2
}

results = []

for name, base_model_class in architectures.items():
    print(f"\n{'='*60}")
    print(f"Testing: {name}")
    print(f"{'='*60}")
    
    # Create model
    base = base_model_class(
        include_top=False,
        weights='imagenet',
        input_shape=(IMG_SIZE, IMG_SIZE, 3)
    )
    base.trainable = False
    
    model = models.Sequential([
        base,
        layers.GlobalAveragePooling2D(),
        layers.Dropout(0.3),
        layers.Dense(len(STYLES), activation='softmax')
    ])
    
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss='categorical_crossentropy',
        metrics=['accuracy', 'top_k_categorical_accuracy']
    )
    
    # Train (quick - just 5 epochs for comparison)
    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=5,
        verbose=0
    )
    
    # Evaluate
    test_loss, test_acc, test_top3 = model.evaluate(test_ds, verbose=0)
    
    results.append({
        'Architecture': name,
        'Val Accuracy': history.history['val_accuracy'][-1],
        'Test Accuracy': test_acc,
        'Top-3 Accuracy': test_top3,
        'Parameters': model.count_params()
    })
    
    print(f"✅ {name}: Test Acc = {test_acc:.4f}, Top-3 = {test_top3:.4f}")

# Results comparison
df_comparison = pd.DataFrame(results)
df_comparison = df_comparison.sort_values('Test Accuracy', ascending=False)

print("\n📊 RESULTS COMPARISON")
print(df_comparison.to_string(index=False))

# Visualization
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

df_comparison.plot(x='Architecture', y='Test Accuracy', kind='barh', ax=ax1, legend=False)
ax1.set_title('Test Accuracy by Architecture', fontsize=14)
ax1.set_xlabel('Accuracy')

df_comparison.plot(x='Architecture', y=['Test Accuracy', 'Top-3 Accuracy'], kind='barh', ax=ax2)
ax2.set_title('Accuracy Metrics Comparison', fontsize=14)
ax2.set_xlabel('Accuracy')

plt.tight_layout()
plt.savefig(f'{OUTPUT_PATH}/cnn_comparison.png', dpi=150)
plt.show()
```

---

### Template Objectif 2 (NLP)

**Cellule complète pour API gratuite Hugging Face** :
```python
# ========== NLP with Free Hugging Face Models ==========
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import torch

print("🤖 Loading free Arabic NLP models...")

# 1. Translation (Arabic → English) - FREE
print("\n1️⃣ Loading translation model...")
translator = pipeline(
    "translation", 
    model="Helsinki-NLP/opus-mt-ar-en",
    device=0 if torch.cuda.is_available() else -1
)

# 2. Text classification - FREE  
print("2️⃣ Loading text classification model...")
classifier = pipeline(
    "text-classification",
    model="CAMeL-Lab/bert-base-arabic-camelbert-msa-sentiment",
    device=0 if torch.cuda.is_available() else -1
)

# Load annotations
print("\n📄 Loading OCR annotations...")
annotations = []
with open('/content/drive/MyDrive/Notebooks/annotations_cleaned.txt', 'r', encoding='utf-8') as f:
    for line in f:
        if '\t' in line:
            img_path, text = line.strip().split('\t', 1)
            style = img_path.split('/')[0]
            annotations.append({'image': img_path, 'text': text, 'style': style})

df_annotations = pd.DataFrame(annotations)
print(f"✅ Loaded {len(df_annotations)} annotations")

# Analyze texts
print("\n🔍 Analyzing texts with LLM...")
results = []

for idx, row in tqdm(df_annotations.head(50).iterrows(), total=50, desc="Processing"):
    text_ar = row['text']
    style = row['style']
    
    # Translation
    try:
        translation = translator(text_ar[:512])[0]['translation_text']
    except:
        translation = "Error"
    
    # Sentiment
    try:
        sentiment = classifier(text_ar[:512])[0]
    except:
        sentiment = {'label': 'Unknown', 'score': 0.0}
    
    # Text type classification (rule-based for free version)
    text_type = "literary"
    if any(word in text_ar for word in ['الله', 'بسم', 'الرحمن', 'الرحيم']):
        text_type = "religious"
    elif len(text_ar.split()) < 10:
        text_type = "proverb"
    
    results.append({
        'image': row['image'],
        'style': style,
        'text_arabic': text_ar,
        'text_english': translation,
        'text_type': text_type,
        'sentiment': sentiment['label'],
        'confidence': sentiment['score']
    })

df_results = pd.DataFrame(results)

# Style-Text Analysis
print("\n📊 Style-Text Appropriateness Analysis")

style_text_types = df_results.groupby(['style', 'text_type']).size().unstack(fill_value=0)
print(style_text_types)

# Historical context (pre-defined database)
style_history = {
    'kufi': {'period': '7th-10th century', 'region': 'Arabia', 'usage': 'Early Qurans, architectural'},
    'naskh': {'period': '10th century+', 'region': 'Middle East', 'usage': 'Books, manuscripts'},
    'thuluth': {'period': '11th century+', 'region': 'Ottoman Empire', 'usage': 'Monumental, decorative'},
    'diwani': {'period': '16th-19th century', 'region': 'Ottoman Empire', 'usage': 'Official documents'},
    'maghribi': {'period': '10th century+', 'region': 'North Africa', 'usage': 'Qurans, manuscripts'},
    'rekaa': {'period': 'Modern', 'region': 'Turkey, Arabia', 'usage': 'Everyday writing'},
}

# Add historical context
df_results['historical_period'] = df_results['style'].map(lambda x: style_history.get(x, {}).get('period', 'Unknown'))
df_results['historical_region'] = df_results['style'].map(lambda x: style_history.get(x, {}).get('region', 'Unknown'))

# Save results
df_results.to_csv(f'{OUTPUT_PATH}/nlp_semantic_analysis.csv', index=False)
print(f"\n✅ Results saved to {OUTPUT_PATH}/nlp_semantic_analysis.csv")

# Visualizations
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# 1. Text type by style
style_text_types.plot(kind='bar', ax=axes[0, 0], stacked=True)
axes[0, 0].set_title('Text Types by Calligraphy Style')
axes[0, 0].set_xlabel('Style')
axes[0, 0].set_ylabel('Count')

# 2. Sentiment distribution
df_results['sentiment'].value_counts().plot(kind='pie', ax=axes[0, 1], autopct='%1.1f%%')
axes[0, 1].set_title('Sentiment Distribution')

# 3. Historical period distribution
df_results.groupby('historical_period').size().plot(kind='barh', ax=axes[1, 0])
axes[1, 0].set_title('Images by Historical Period')

# 4. Text length by style
df_results['text_length'] = df_results['text_arabic'].str.len()
df_results.boxplot(column='text_length', by='style', ax=axes[1, 1])
axes[1, 1].set_title('Text Length Distribution by Style')

plt.tight_layout()
plt.savefig(f'{OUTPUT_PATH}/nlp_analysis.png', dpi=150)
plt.show()
```

---

### Template Objectif 3 (OCR Comparison)

**Cellule Tesseract** :
```python
# ========== TESSERACT OCR ==========
!apt-get install -qq tesseract-ocr tesseract-ocr-ara > /dev/null 2>&1
import pytesseract
from PIL import Image

print("✅ Tesseract installed")

def tesseract_ocr(image_path):
    img = Image.open(image_path)
    # Test different PSM modes
    results = {}
    for psm in [6, 7, 13]:
        text = pytesseract.image_to_string(img, lang='ara', config=f'--psm {psm}')
        results[f'psm_{psm}'] = text.strip()
    # Return best (longest)
    best = max(results.items(), key=lambda x: len(x[1]))
    return best[1]

# Test on dataset
tesseract_results = []
for _, row in tqdm(df_test.iterrows(), total=len(df_test), desc="Tesseract"):
    img_path = row['full_path']
    truth = row['text']
    
    pred = tesseract_ocr(img_path)
    cer = calculate_cer(pred, truth)
    
    tesseract_results.append({
        'prediction': pred,
        'ground_truth': truth,
        'cer': cer
    })

df_tesseract = pd.DataFrame(tesseract_results)
print(f"\n📊 Tesseract CER: {df_tesseract['cer'].mean()*100:.2f}%")
```

---

## 🚀 Action Immédiate

**Pour créer les notebooks rapidement** :

1. **Objectif 1** : Copier `02_Classification_Final.ipynb`, ajouter section CNN comparison
2. **Objectif 2** : Créer nouveau, utiliser template API gratuite ci-dessus
3. **Objectif 3** : Copier `08_OCR_FINAL`, ajouter Tesseract, OpenCV, Google Vision
4. **Objectif 4** : Copier `01_EDA_Analysis.ipynb`, ajouter diagnostics

**Fichiers README déjà créés** :
- `01_Classification_Research.md` ✅
- `02_NLP_Semantic_Research.md` ✅
- `03_Comparative_Study_Research.md` ✅
- `04_Dataset_Documentation_Research.md` ✅

**Il ne manque que les notebooks `.ipynb` à créer avec ces templates !**
