# 🔧 Dépannage Notebook 2 - Erreur 429 Rate Limit

## ❌ Problème

```
Erreur: 429 - Provider returned error
google/gemini-2.0-flash-exp:free is temporarily rate-limited upstream
```

## ✅ Solutions

### Solution 1 : Changer de Modèle (RAPIDE) ⭐

**Dans la cellule "Configuration API"**, remplacez le modèle :

```python
# ❌ Ancien (surchargé)
OPENROUTER_MODEL = "google/gemini-2.0-flash-exp:free"

# ✅ Nouveau (stable) - CHOISIR UN:
OPENROUTER_MODEL = "meta-llama/llama-3.2-3b-instruct:free"  # Recommandé
# ou
OPENROUTER_MODEL = "mistralai/mistral-7b-instruct:free"
# ou  
OPENROUTER_MODEL = "qwen/qwen-2-7b-instruct:free"
```

**Puis** : Re-exécuter à partir de la cellule "Configuration API"

---

### Solution 2 : Utiliser Groq (2 MIN) ⚡

Groq est **ultra rapide** et **100% gratuit**.

**Étapes** :

1. **Créer compte** : https://console.groq.com
2. **Settings → API Keys → Create API Key**
3. **Copier** la clé `gsk_...`

**Dans le notebook** :

```python
# Désactiver OpenRouter
USE_OPENROUTER = False

# Activer Groq
USE_GROQ = True
GROQ_API_KEY = "gsk_VOTRE_CLE_ICI"  # 👈 Coller
```

**Avantages Groq** :
- ✅ Aucun rate limit
- ✅ Ultra rapide (LPU inference)
- ✅ Llama 3.1 excellent
- ✅ Gratuit illimité

---

### Solution 3 : Attendre et Réessayer

Le notebook **réessaie automatiquement 3 fois** avec délais.

**Si l'erreur persiste** :
- Attendre **5-10 minutes**
- Re-exécuter la cellule

---

### Solution 4 : Vérifier Crédits OpenRouter

1. Aller sur : https://openrouter.ai/credits
2. Vérifier si vous avez des crédits
3. Si 0 :
   - Utiliser modèles `:free` (gratuits)
   - Ou acheter crédits ($5 = ~5000 analyses)

---

## 📊 Modèles OpenRouter Recommandés

| Modèle | Stabilité | Qualité Arabe | Rate Limit |
|--------|-----------|---------------|------------|
| **llama-3.2-3b-instruct:free** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Très rare |
| **mistral-7b-instruct:free** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Rare |
| **qwen-2-7b-instruct:free** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Très rare |
| gemini-2.0-flash-exp:free | ⭐⭐ | ⭐⭐⭐⭐⭐ | **FRÉQUENT** ⚠️ |
| gemma-2-9b-it:free | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Moyen |

**Recommandation** : `llama-3.2-3b-instruct:free` ou Groq

---

## 🔄 Étapes Complètes de Correction

### Étape 1 : Modifier le Modèle

**Cellule "Configuration API"** :

```python
OPENROUTER_MODEL = "meta-llama/llama-3.2-3b-instruct:free"
```

### Étape 2 : Re-exécuter depuis Configuration

```
Runtime → Restart runtime
Puis Run all
```

### Étape 3 : Si Toujours Erreur 429

**Passer à Groq** :

```python
USE_OPENROUTER = False
USE_GROQ = True
GROQ_API_KEY = "gsk_..."  # https://console.groq.com
```

---

## 💡 Prévenir les Erreurs 429

### 1. Analyser Moins d'Images

**Cellule "Exemple d'Analyse"** :

```python
# ❌ Ancien
for style in STYLES[:3]:  # 3 styles

# ✅ Nouveau  
for style in STYLES[:1]:  # 1 style seulement
```

### 2. Augmenter les Délais

**Le notebook ajoute déjà des délais de 3s**. Pour augmenter :

```python
time.sleep(5)  # Au lieu de 3
```

### 3. Utiliser Groq (Pas de Limite)

Groq n'a **aucune limite** avec modèles gratuits :
- Llama 3.1 : Illimité
- Gemma 2 : Illimité
- Mixtral : Illimité

---

## 🆘 Erreur Persiste ?

### Vérification 1 : API Key Valide

```python
# Test simple
import requests

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={"Authorization": f"Bearer {OPENROUTER_API_KEY}"},
    json={"model": "meta-llama/llama-3.2-3b-instruct:free", "messages": [{"role": "user", "content": "Hi"}]}
)

print(response.status_code)  # Doit être 200
print(response.json())
```

Si **401** : API key invalide  
Si **429** : Rate limit (changer modèle)  
Si **402** : Crédits insuffisants

### Vérification 2 : Liste des Modèles Disponibles

```python
import requests

response = requests.get(
    "https://openrouter.ai/api/v1/models",
    headers={"Authorization": f"Bearer {OPENROUTER_API_KEY}"}
)

# Filtrer modèles gratuits
models = response.json()['data']
free_models = [m['id'] for m in models if ':free' in m['id']]
print("Modèles gratuits disponibles:")
for m in free_models[:10]:
    print(f"  • {m}")
```

---

## 📝 Résumé

**ERREUR 429** = Trop de requêtes sur ce modèle

**SOLUTIONS** :
1. ⭐ **Changer modèle** : `llama-3.2-3b-instruct:free`
2. ⭐ **Utiliser Groq** : https://console.groq.com (2 min)
3. Attendre 5-10 min
4. Analyser moins d'images

**PRÉFÉRENCE** : **Groq** (aucune limite, ultra rapide)

---

## ✅ Configuration Groq Recommandée

```python
# Dans cellule "Configuration API"

USE_OPENROUTER = False  # ❌ Désactiver
USE_GROQ = True  # ✅ Activer
GROQ_API_KEY = "gsk_..."  # Votre clé de https://console.groq.com
GROQ_MODEL = "llama-3.1-8b-instant"  # Gratuit, rapide, excellent
```

**Puis** : `Runtime → Run all`

**Résultat** : Aucune erreur 429, analyses complètes en 2x plus rapide !

---

**Questions ?** Voir `GUIDE_NOTEBOOK_2_NLP.md` pour guide complet
