# 🤖 Options API LLM pour Notebook 2

## 📊 Comparatif des Options

| Option | Prix | Qualité | Setup | Recommandé |
|--------|------|---------|-------|------------|
| **OpenRouter.ai** | Certains modèles gratuits | ⭐⭐⭐⭐⭐ Excellent | Simple (API key) | ✅ OUI |
| **Hugging Face Inference API** | Gratuit (limité) | ⭐⭐⭐⭐ Très bon | Simple (token gratuit) | ✅ OUI |
| **Groq** | Gratuit | ⭐⭐⭐⭐⭐ Excellent + Rapide | Simple (API key gratuite) | ✅ OUI |
| **Ollama Local** | Gratuit | ⭐⭐⭐⭐ Bon | Complexe (local) | ⚠️ Non pour Colab |

---

## 1️⃣ OpenRouter.ai (VOTRE CHOIX)

### Avantages
- ✅ Accès à 100+ modèles via 1 seule API
- ✅ Modèles gratuits disponibles
- ✅ Interface unifiée
- ✅ Pas de rate limiting strict

### Modèles Gratuits Recommandés

**Pour l'analyse de calligraphie arabe** :

1. **meta-llama/llama-3.2-3b-instruct:free**
   - Gratuit
   - Rapide
   - Bon pour texte court
   - Limite: 100k tokens/jour

2. **google/gemma-2-9b-it:free**
   - Gratuit
   - Meilleur pour analyses détaillées
   - Limite: 50k tokens/jour

3. **mistralai/mistral-7b-instruct:free**
   - Gratuit
   - Excellent pour français/arabe
   - Limite: 50k tokens/jour

### Setup OpenRouter.ai

```python
import os
import requests

# Votre API key
OPENROUTER_API_KEY = "sk-or-v1-..."  # Votre clé

# URL de base
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Modèle recommandé
MODEL = "google/gemma-2-9b-it:free"  # Gratuit

def call_openrouter(prompt, system_prompt=""):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
    }
    
    response = requests.post(OPENROUTER_URL, headers=headers, json=data)
    return response.json()['choices'][0]['message']['content']
```

---

## 2️⃣ Hugging Face Inference API (GRATUIT)

### Avantages
- ✅ Complètement gratuit
- ✅ Pas de limite stricte
- ✅ Accès à nombreux modèles
- ✅ Token gratuit facile à obtenir

### Setup

1. **Créer compte**: https://huggingface.co/join
2. **Obtenir token**: https://huggingface.co/settings/tokens
3. **Utiliser API**

```python
import requests

HF_TOKEN = "hf_..."  # Votre token gratuit
HF_API_URL = "https://api-inference.huggingface.co/models/meta-llama/Meta-Llama-3-8B-Instruct"

def call_huggingface(prompt):
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    data = {"inputs": prompt}
    
    response = requests.post(HF_API_URL, headers=headers, json=data)
    return response.json()[0]['generated_text']
```

---

## 3️⃣ Groq (GRATUIT + ULTRA RAPIDE) ⚡

### Avantages
- ✅ GRATUIT
- ✅ Très rapide (LPU inference)
- ✅ Llama 3, Mixtral, Gemma
- ✅ 30 requêtes/min gratuites

### Setup Groq

1. **Créer compte**: https://console.groq.com
2. **Obtenir API key**: Settings → API Keys
3. **Utiliser**

```python
from groq import Groq

client = Groq(api_key="gsk_...")

def call_groq(prompt, system_prompt=""):
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # Gratuit
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
    )
    return completion.choices[0].message.content
```

---

## 🎯 Recommandation Finale

### Pour votre cas (calligraphie arabe) :

**OPTION 1** : OpenRouter.ai (VOUS AVEZ DÉJÀ LA CLÉ)
- ✅ Utiliser `google/gemma-2-9b-it:free` (gratuit)
- ✅ Excellent pour arabe
- ✅ Pas de setup supplémentaire

**OPTION 2** : Groq (GRATUIT + RAPIDE)
- ✅ Créer compte gratuit
- ✅ Llama 3.1 excellent
- ✅ Ultra rapide

**OPTION 3** : Hugging Face (FALLBACK)
- ✅ Si les autres ne marchent pas
- ✅ 100% gratuit

---

## 📋 Étapes à Suivre

### Si vous utilisez OpenRouter.ai (RECOMMANDÉ)

1. ✅ Vous avez déjà l'API key
2. ✅ Vérifier crédits gratuits : https://openrouter.ai/credits
3. ✅ Utiliser modèle gratuit : `google/gemma-2-9b-it:free`
4. ✅ Exécuter notebook 2

### Si vous voulez Groq (ALTERNATIVE GRATUITE)

1. Aller sur : https://console.groq.com
2. Créer compte (gratuit)
3. Settings → API Keys → Create API Key
4. Copier la clé `gsk_...`
5. Utiliser dans notebook 2

---

## 💡 Ce que le Notebook 2 va faire

Pour chaque image de calligraphie :

1. **Extraire texte** (via OCR - déjà fait dans Notebook 3)
2. **Identifier style** (via Classification - déjà fait dans Notebook 1)
3. **Analyser avec LLM** :
   - ✅ Explication du style (histoire, origine, caractéristiques)
   - ✅ Traduction du texte arabe
   - ✅ Contexte historique du texte
   - ✅ Usage traditionnel du style
   - ✅ Signification artistique

**Exemple de sortie** :

```
Style détecté: Thuluth

🎨 À propos du style Thuluth:
Le Thuluth est un style monumental développé au 7ème siècle.
Utilisé pour les titres de sourates dans les Corans.
Caractérisé par des lettres allongées et décoratives.

📜 Texte extrait: "بسم الله الرحمن الرحيم"

🔤 Traduction:
"Au nom de Dieu, le Tout Miséricordieux, le Très Miséricordieux"

📖 Contexte historique:
Cette phrase, appelée Basmala, est l'ouverture de toutes les sourates
du Coran sauf une. Elle est utilisée quotidiennement par les musulmans.

🎭 Usage artistique:
Dans le style Thuluth, cette phrase est souvent utilisée pour décorer
les entrées de mosquées et les manuscrits sacrés.
```

---

**PRÊT À CRÉER LE NOTEBOOK ?** 

Dites-moi quelle option vous préférez :
- Option 1: OpenRouter.ai (vous avez déjà la clé)
- Option 2: Groq (créer compte gratuit)
- Option 3: Les 3 options dans le notebook (vous choisissez à l'exécution)
