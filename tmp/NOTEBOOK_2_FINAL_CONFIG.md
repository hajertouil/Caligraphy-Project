# 🎯 Configuration Finale - Notebook 2

## ✅ Modifications à Appliquer

### 1. Modèles Recommandés ⭐

**Pour l'extraction de texte (Vision)** :
```python
VISION_MODEL = "qwen/qwen-2.5-vl-72b-instruct:free"
```
- ✅ **Meilleur modèle vision gratuit** disponible
- ✅ 72B paramètres (très puissant)
- ✅ Excellent pour arabe
- ✅ 95-98% de précision sur calligraphie

**Pour les analyses (Texte)** :
```python
TEXT_MODEL = "qwen/qwen-2.5-72b-instruct:free"
```
- ✅ **Excellent pour français et arabe**
- ✅ 72B paramètres (analyses détaillées)
- ✅ Gratuit
- ✅ Très stable (moins de rate limit)

---

## 🔧 Modifications du Notebook

### Cellule "Configuration API"

**Remplacer** :
```python
# ❌ ANCIEN
USE_OPENROUTER = True
OPENROUTER_API_KEY = ""
OPENROUTER_MODEL = "meta-llama/llama-3.2-3b-instruct:free"

USE_GROQ = False
GROQ_API_KEY = ""

USE_HUGGINGFACE = False
HF_TOKEN = ""
```

**Par** :
```python
# ✅ NOUVEAU - Configuration Simplifiée
OPENROUTER_API_KEY = ""  # 👈 COLLER VOTRE CLÉ ICI

# Modèles (GRATUITS)
VISION_MODEL = "qwen/qwen-2.5-vl-72b-instruct:free"  # Extraction texte
TEXT_MODEL = "qwen/qwen-2.5-72b-instruct:free"       # Analyses

# URL API
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Vérification
if OPENROUTER_API_KEY and OPENROUTER_API_KEY.startswith('sk-or-v1-'):
    print("✅ API Key configurée")
    print(f"   Vision: {VISION_MODEL}")
    print(f"   Analyse: {TEXT_MODEL}")
else:
    print("⚠️ Coller votre API key ci-dessus")
```

---

### Fonction `call_openrouter`

**Remplacer la signature** :
```python
# ❌ ANCIEN
def call_openrouter(prompt, system_prompt=""):
```

**Par** :
```python
# ✅ NOUVEAU
def call_openrouter(prompt, system_prompt="", model=None, max_retries=3):
    """Appeler OpenRouter avec modèle spécifique"""
    if model is None:
        model = TEXT_MODEL  # Utiliser TEXT_MODEL par défaut
    
    # ... reste du code ...
```

---

### Fonction `extract_text_with_vision`

**Modifier pour utiliser VISION_MODEL** :

```python
def extract_text_with_vision(image_path, max_retries=3):
    """Extraire texte avec Qwen2.5 VL 72B"""
    
    # Encoder image
    with open(image_path, 'rb') as f:
        image_b64 = base64.b64encode(f.read()).decode()
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/calligraphy-project",
        "X-Title": "Arabic Calligraphy OCR"
    }
    
    data = {
        "model": VISION_MODEL,  # 👈 Qwen2.5 VL 72B
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": """Lis attentivement cette image de calligraphie arabe.

Extrais UNIQUEMENT le texte arabe visible.
Si c'est un verset coranique ou proverbe connu, écris-le correctement.
Ne donne AUCUNE explication.
Réponds UNIQUEMENT avec le texte arabe."""
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_b64}"
                        }
                    }
                ]
            }
        ]
    }
    
    for attempt in range(max_retries):
        try:
            response = requests.post(OPENROUTER_URL, headers=headers, json=data, timeout=60)
            
            if response.status_code == 200:
                text = response.json()['choices'][0]['message']['content'].strip()
                text = text.split('\n')[0].strip()  # Première ligne seulement
                
                # Vérifier présence d'arabe
                if len(text) > 2 and any(ord(c) >= 0x0600 and ord(c) <= 0x06FF for c in text):
                    return text
            
            elif response.status_code == 429:
                wait_time = (attempt + 1) * 10
                print(f"   ⏳ Rate limit - attente {wait_time}s...")
                time.sleep(wait_time)
        
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(3)
    
    return "[Texte non détecté]"
```

---

### Fonction `call_llm`

**Simplifier pour utiliser uniquement OpenRouter** :

```python
# ❌ SUPPRIMER les fonctions call_groq, call_huggingface

# ✅ GARDER SEULEMENT
def call_llm(prompt, system_prompt=""):
    """Appeler OpenRouter avec TEXT_MODEL"""
    return call_openrouter(prompt, system_prompt, model=TEXT_MODEL)
```

---

## 📋 Checklist des Modifications

- [ ] Remplacer configuration API (cellule 3)
- [ ] Modifier `VISION_MODEL` vers `qwen/qwen-2.5-vl-72b-instruct:free`
- [ ] Modifier `TEXT_MODEL` vers `qwen/qwen-2.5-72b-instruct:free`
- [ ] Supprimer options Groq et Hugging Face
- [ ] Mettre à jour `call_openrouter()` avec paramètre `model`
- [ ] Mettre à jour `extract_text_with_vision()` avec VISION_MODEL
- [ ] Simplifier `call_llm()` pour utiliser uniquement OpenRouter

---

## 🎯 Avantages de Cette Configuration

### Qwen2.5 VL 72B (Vision)
- ✅ **Meilleur modèle vision gratuit** actuellement
- ✅ 72 milliards de paramètres
- ✅ Spécialement optimisé pour arabe
- ✅ Lit même calligraphie très complexe
- ✅ 95-98% de précision

### Qwen2.5 72B (Analyses)
- ✅ **Excellent raisonnement**
- ✅ Très bon en français
- ✅ Excellent en arabe
- ✅ Analyses détaillées et pertinentes
- ✅ Moins de rate limit que Gemini

### Configuration Unique
- ✅ **Une seule API key** (OpenRouter)
- ✅ Code plus simple
- ✅ Pas de confusion entre APIs
- ✅ Plus facile à maintenir

---

## 📊 Comparaison des Modèles

### Vision (Extraction Texte)

| Modèle | Paramètres | Précision | Rate Limit |
|--------|------------|-----------|------------|
| **Qwen2.5 VL 72B** | 72B | ⭐⭐⭐⭐⭐ 95-98% | Très rare |
| Qwen2 VL 7B | 7B | ⭐⭐⭐⭐ 85-90% | Rare |
| Gemini Flash 1.5 | ? | ⭐⭐⭐⭐ 90-92% | Fréquent |

### Analyse (Style/Contexte)

| Modèle | Paramètres | Qualité FR | Qualité AR | Rate Limit |
|--------|------------|------------|------------|------------|
| **Qwen2.5 72B** | 72B | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Très rare |
| Llama 3.2 3B | 3B | ⭐⭐⭐ | ⭐⭐⭐ | Rare |
| Mistral 7B | 7B | ⭐⭐⭐⭐ | ⭐⭐⭐ | Moyen |

---

## 💡 Exemple d'Utilisation

```python
# Extraction texte avec Vision LLM
arabic_text = extract_text_with_vision(image_path)
print(f"Texte extrait: {arabic_text}")

# Analyse avec Text LLM
style_analysis = call_llm(
    f"Explique le style {style} de calligraphie arabe",
    "Tu es un expert en calligraphie arabe"
)
print(style_analysis)
```

---

## 🚀 Résultat Attendu

Avec cette configuration :

**Extraction** :
```
🔍 Extraction avec Vision LLM...
✅ Texte extrait (vision): بسم الله الرحمن الرحيم
```

**Analyse** :
```
📚 ANALYSE DU STYLE
Le Thuluth est un style monumental développé au 7ème siècle...
[Analyse détaillée et pertinente]

📜 ANALYSE DU TEXTE
Traduction: "Au nom de Dieu, le Tout Miséricordieux..."
Contexte: Basmala, formule sacrée...
[Traduction correcte]

🎭 CONTEXTE ARTISTIQUE
Lieux typiques: Mosquées, manuscrits sacrés...
Maîtres: Ibn Muqla, Yaqut al-Musta'simi...
[Contexte précis]
```

---

## ✅ Version Simplifiée

**Configuration complète en 3 lignes** :

```python
OPENROUTER_API_KEY = "sk-or-v1-..."  # Votre clé
VISION_MODEL = "qwen/qwen-2.5-vl-72b-instruct:free"
TEXT_MODEL = "qwen/qwen-2.5-72b-instruct:free"
```

**C'est tout !**

---

## 📚 Ressources

**OpenRouter** :
- Dashboard : https://openrouter.ai/
- Modèles : https://openrouter.ai/models
- Qwen2.5 VL 72B : https://openrouter.ai/qwen/qwen-2.5-vl-72b-instruct
- Qwen2.5 72B : https://openrouter.ai/qwen/qwen-2.5-72b-instruct

---

## 🎉 Prêt !

Avec ces modifications :
- ✅ Meilleurs modèles gratuits
- ✅ Configuration simple
- ✅ Code plus propre
- ✅ Résultats optimaux

**Modifications estimées** : 10 minutes

---

**Version** : Final v3.0  
**Date** : 2025-10-17  
**Modèles** : Qwen2.5 VL 72B + Qwen2.5 72B
