# 🚀 Quick Start - Notebook 2 : 3 Minutes Chrono

## ✅ Fichier Créé

`notebooks/02_NLP_Semantic_Complete.ipynb` ← **100% prêt**

---

## 🎯 Configuration en 3 Minutes

### Option A : OpenRouter.ai (VOUS AVEZ LA CLÉ) ⭐

**Étape 1** : Ouvrir le notebook dans Colab

**Étape 2** : Trouver cette cellule :

```python
# ==================== CONFIGURATION API ====================

# OPTION 1: OpenRouter.ai (RECOMMANDÉ - VOUS AVEZ LA CLÉ)
USE_OPENROUTER = True  # ✅ Déjà True
OPENROUTER_API_KEY = ""  # 👈👈👈 COLLER ICI
```

**Étape 3** : Coller votre clé entre les guillemets :

```python
OPENROUTER_API_KEY = "sk-or-v1-123abc456def..."  # ✅ Comme ça
```

**Étape 4** : Run all

✅ **TERMINÉ !**

---

### Option B : Groq (2 MIN SETUP)

**Si vous n'avez pas encore de clé ou voulez tester Groq :**

1. **Aller sur** : https://console.groq.com
2. **Sign Up** (30 secondes)
3. **Settings → API Keys**
4. **Create API Key**
5. **Copier** la clé `gsk_...`

**Dans le notebook** :

```python
# OPTION 2: Groq
USE_OPENROUTER = False  # ❌ Désactiver OpenRouter
USE_GROQ = True  # ✅ Activer Groq
GROQ_API_KEY = "gsk_123abc456def..."  # 👈 Coller ici
```

✅ **TERMINÉ !**

---

## 📋 Checklist Rapide

Avant de lancer :

- [ ] API key collée dans le notebook
- [ ] `USE_OPENROUTER = True` (ou `USE_GROQ = True`)
- [ ] Google Drive monté
- [ ] Chemins `DATASET_PATH` corrects

---

## 🎬 Exécution

```
Runtime → Run all
```

**Temps** : 5-10 minutes

**Résultat** :
- `calligraphy_report.html` ← Rapport visuel professionnel
- `nlp_analysis_results.json` ← Données brutes

---

## 💡 Modèles Recommandés

### OpenRouter.ai

**Gratuit et excellent pour arabe** :
```python
OPENROUTER_MODEL = "google/gemma-2-9b-it:free"  # ✅ Par défaut
```

**Alternatives gratuites** :
```python
OPENROUTER_MODEL = "meta-llama/llama-3.2-3b-instruct:free"
OPENROUTER_MODEL = "mistralai/mistral-7b-instruct:free"
```

### Groq

**Ultra rapide** :
```python
GROQ_MODEL = "llama-3.1-8b-instant"  # ✅ Par défaut
```

**Plus puissant** :
```python
GROQ_MODEL = "llama-3.1-70b-versatile"  # Limite: 30 req/min
```

---

## 🔧 Personnalisation Rapide

### Analyser Plus d'Images

Cellule 6 :
```python
for style in STYLES[:3]:  # ← Changer 3 en 9
```

### Modifier Langue de Sortie

Cellule 5, fonction `analyze_calligraphy()` :
```python
system_prompt = """Tu es un expert en calligraphie arabe.
Réponds en français."""  # ← Changer en "Réponds en anglais"
```

---

## 🐛 Problèmes Fréquents

### ❌ "Invalid API key"

**Solution** :
- Vérifier que la clé est complète (commence par `sk-or-v1-` pour OpenRouter)
- Vérifier les crédits : https://openrouter.ai/credits
- Essayer de regénérer la clé

### ❌ "Rate limit exceeded"

**Solution** :
```python
time.sleep(5)  # Augmenter le délai entre requêtes
```

### ❌ "No module named 'groq'"

**Solution** :
```python
!pip install -q groq  # Réexécuter cellule d'installation
```

---

## 📊 Budget Estimé

### OpenRouter.ai (Gratuit)

- **Gemma 2 9B** : 50,000 tokens/jour
- **1 analyse complète** : ~800 tokens
- **Budget** : ~60 images/jour gratuit

### Groq (Gratuit)

- **Llama 3.1 8B** : Illimité (30 req/min)
- **Budget** : ~1,800 images/heure

---

## 📚 Documentation

| Fichier | Description |
|---------|-------------|
| `GUIDE_NOTEBOOK_2_NLP.md` | Guide complet détaillé |
| `LLM_API_OPTIONS.md` | Comparatif des 3 options API |
| `02_NLP_Semantic_Complete.ipynb` | Le notebook lui-même |

---

## ✅ Résultat Attendu

Pour chaque image :

```
═══════════════════════════════════════════════════════════════════════════
🎨 Style: KUFI
═══════════════════════════════════════════════════════════════════════════

📜 Texte arabe: الله أكبر

📚 ANALYSE DU STYLE
──────────────────────────────────────────────────────────────────────────
Le Kufi est le plus ancien style de calligraphie arabe, développé dans 
la ville de Koufa en Irak au 7ème siècle. Il se caractérise par des 
formes géométriques, angulaires et carrées, avec une emphase sur 
l'horizontalité des lignes.

Ce style était initialement utilisé pour transcrire les premiers Corans 
et les inscriptions monumentales. Les lettres sont généralement courtes 
verticalement et allongées horizontalement...

📖 ANALYSE DU TEXTE
──────────────────────────────────────────────────────────────────────────
1. Traduction:
   "Dieu est le Plus Grand"

2. Contexte:
   Il s'agit du Takbir (التكبير), une formule sacrée en Islam prononcée 
   lors de l'appel à la prière, pendant les prières, et dans de nombreux 
   contextes religieux...

3. Signification spirituelle:
   Cette phrase affirme la grandeur absolue de Dieu et est utilisée pour 
   rappeler la présence divine et l'humilité humaine...

4. Appropriation au style Kufi:
   Le Kufi, par sa nature géométrique et monumentale, est parfait pour 
   calligraphier le Takbir sur les façades de mosquées...

🎭 CONTEXTE ARTISTIQUE
──────────────────────────────────────────────────────────────────────────
1. Lieux typiques:
   - Dôme du Rocher à Jérusalem (691 CE)
   - Grande Mosquée de Kairouan, Tunisie
   - Mosquée de Cordoue, Espagne
   - Inscriptions sur pièces de monnaie anciennes

2. Maîtres calligraphes:
   - Ibn al-Bawwab (11ème siècle)
   - Ali ibn Hilal (Ibn al-Bawwab)
   - Les calligraphes ottomans ont développé des variations

3. Valeur artistique:
   Cette pièce démontre la maîtrise du calligraphe dans l'équilibre entre 
   géométrie stricte et expression artistique...

4. Conseils d'appréciation:
   Observer la symétrie, les proportions mathématiques, l'espacement 
   régulier entre les lettres...
═══════════════════════════════════════════════════════════════════════════
```

---

## 🎉 C'est Tout !

**3 actions** :
1. Coller votre API key OpenRouter.ai
2. Run all
3. Télécharger le rapport HTML

**Temps total** : 3 minutes configuration + 5-10 minutes exécution

---

## 📞 Besoin d'Aide ?

**OpenRouter** :
- Dashboard : https://openrouter.ai/
- Support : https://openrouter.ai/docs

**Groq** :
- Console : https://console.groq.com
- Docs : https://console.groq.com/docs

**Projet** :
- Voir `GUIDE_NOTEBOOK_2_NLP.md` pour guide complet
- Voir `LLM_API_OPTIONS.md` pour comparatif

---

**Prêt ? GO !** 🚀
