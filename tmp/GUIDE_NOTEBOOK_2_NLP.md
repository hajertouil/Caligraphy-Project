# 🚀 Guide Rapide - Notebook 2 : NLP & LLM

## ✅ Notebook Créé et Prêt !

**Fichier** : `notebooks/02_NLP_Semantic_Complete.ipynb`

---

## 🎯 Ce que le Notebook Fait

Pour chaque image de calligraphie :

1. **Extrait le texte arabe** (via EasyOCR)
2. **Identifie le style** (automatique)
3. **Analyse avec LLM** :
   - ✅ Histoire et origine du style
   - ✅ Caractéristiques visuelles
   - ✅ Traduction du texte arabe
   - ✅ Contexte historique/religieux
   - ✅ Signification artistique
   - ✅ Maîtres calligraphes célèbres
   - ✅ Usage traditionnel

4. **Génère rapport HTML** avec toutes les analyses

---

## 🔑 Configuration des API (IMPORTANT)

### Option 1 : OpenRouter.ai (VOUS AVEZ DÉJÀ LA CLÉ) ⭐ RECOMMANDÉ

**Étapes** :

1. Ouvrir le notebook dans Google Colab
2. Aller à la cellule **"2️⃣ Configuration API LLM"**
3. Modifier ces lignes :

```python
USE_OPENROUTER = True  # ✅ Mettre True
OPENROUTER_API_KEY = "sk-or-v1-VOTRE_CLE_ICI"  # 👈 Coller votre clé
```

4. C'est tout ! Exécuter le notebook

**Modèle utilisé** : `google/gemma-2-9b-it:free` (gratuit, excellent pour arabe)

**Avantages** :
- ✅ Gratuit (crédits inclus)
- ✅ Excellent pour arabe
- ✅ Pas de limite stricte
- ✅ Vous avez déjà la clé

---

### Option 2 : Groq (ALTERNATIVE GRATUITE) ⚡

Si vous voulez tester Groq (ultra rapide) :

**Étapes** :

1. Aller sur : https://console.groq.com
2. Créer un compte (gratuit)
3. Cliquer sur **Settings** → **API Keys**
4. Créer une nouvelle clé (copier `gsk_...`)
5. Dans le notebook :

```python
USE_OPENROUTER = False  # Désactiver OpenRouter
USE_GROQ = True  # ✅ Activer Groq
GROQ_API_KEY = "gsk_VOTRE_CLE_ICI"  # 👈 Coller votre clé
```

**Modèle utilisé** : `llama-3.1-8b-instant` (gratuit)

**Avantages** :
- ✅ 100% gratuit
- ✅ Ultra rapide (LPU inference)
- ✅ Llama 3.1 excellent
- ✅ 30 requêtes/min gratuites

---

### Option 3 : Hugging Face (BACKUP)

Si les deux autres ne fonctionnent pas :

**Étapes** :

1. Aller sur : https://huggingface.co/join
2. Créer compte gratuit
3. Aller sur : https://huggingface.co/settings/tokens
4. Créer un token (Read access suffit)
5. Copier le token `hf_...`
6. Dans le notebook :

```python
USE_OPENROUTER = False
USE_GROQ = False
USE_HUGGINGFACE = True  # ✅ Activer HF
HF_TOKEN = "hf_VOTRE_TOKEN_ICI"  # 👈 Coller votre token
```

---

## 📋 Utilisation Pas à Pas

### 1. Ouvrir dans Google Colab

```
File → Upload notebook → Sélectionner 02_NLP_Semantic_Complete.ipynb
```

### 2. Configurer l'API (voir ci-dessus)

Cellule **"2️⃣ Configuration API LLM"** :
- Coller votre API key
- Mettre `True` pour l'option choisie

### 3. Configurer les chemins

Cellule **"4️⃣ Chargement Dataset"** :

```python
DATASET_PATH = '/content/drive/MyDrive/votre_dossier'  # 👈 Modifier
ANNOTATIONS_PATH = '/content/drive/MyDrive/votre_dossier/annotations_cleaned.txt'
```

### 4. Run All

```
Runtime → Run all
```

### 5. Résultats

Le notebook va :
- Analyser 3 images (par défaut, modifiable)
- Générer `calligraphy_report.html`
- Sauvegarder `nlp_analysis_results.json`

---

## 📊 Exemple de Sortie

```
═══════════════════════════════════════════════════════════════════════════
🎨 ANALYSE: THULUTH
═══════════════════════════════════════════════════════════════════════════

📝 Texte extrait: بسم الله الرحمن الرحيم

🤖 Analyse avec LLM en cours...

═══════════════════════════════════════════════════════════════════════════
📚 ANALYSE DU STYLE
═══════════════════════════════════════════════════════════════════════════

Le Thuluth (ثلث) est un style de calligraphie arabe monumental développé 
au 7ème siècle sous le califat abbasside. Son nom signifie "un tiers", 
référence à la proportion entre les lettres droites et courbes.

Ce style se caractérise par des lettres allongées et décoratives, avec 
des courbes élégantes et des hampes prononcées. Les points diacritiques 
sont souvent ornementés...

═══════════════════════════════════════════════════════════════════════════
📜 ANALYSE DU TEXTE
═══════════════════════════════════════════════════════════════════════════

1. Traduction:
"Au nom de Dieu, le Tout Miséricordieux, le Très Miséricordieux"

2. Contexte:
Il s'agit de la Basmala, formule sacrée qui ouvre 113 des 114 sourates 
du Coran. Elle est récitée par les musulmans au début de toute action...

3. Signification spirituelle:
Cette invocation rappelle la présence divine et demande Sa bénédiction...

4. Appropriation au style Thuluth:
Le style Thuluth, par sa nature monumentale et décorative, est 
particulièrement adapté pour calligraphier la Basmala...

═══════════════════════════════════════════════════════════════════════════
🎭 CONTEXTE ARTISTIQUE
═══════════════════════════════════════════════════════════════════════════

1. Lieux typiques:
Entrées de mosquées, frises architecturales, frontispices de manuscrits...

2. Maîtres calligraphes:
Ibn Muqla (10ème siècle), Yaqut al-Musta'simi (13ème siècle)...

3. Valeur artistique:
Cette pièce démontre la maîtrise technique du calligraphe...

4. Conseils d'appréciation:
Observer les proportions parfaites, l'équilibre entre pleins et déliés...
```

---

## 🎨 Fichiers Générés

### 1. `calligraphy_report.html`

Rapport HTML avec :
- Images
- Textes arabes
- Analyses complètes
- Design professionnel

**Télécharger** :
```
Clic droit sur le fichier → Download
```

### 2. `nlp_analysis_results.json`

Données brutes JSON pour :
- Intégration API
- Analyse statistique
- Application web

---

## ⚙️ Personnalisation

### Analyser Plus d'Images

Cellule **"6️⃣ Exemple d'Analyse"** :

```python
# Modifier cette ligne
for style in STYLES[:3]:  # ← Changer 3 en 9 pour tous les styles
```

### Modifier les Prompts

Cellule **"5️⃣ Analyse Sémantique"** :

Fonction `analyze_calligraphy()` :
- Modifier `style_prompt` pour plus de détails
- Modifier `text_prompt` pour focus différent
- Ajouter nouveaux prompts

### Changer le Modèle LLM

**OpenRouter** :
```python
OPENROUTER_MODEL = "anthropic/claude-3-haiku:free"  # Autre modèle
```

**Groq** :
```python
GROQ_MODEL = "llama-3.1-70b-versatile"  # Plus puissant
```

---

## 🐛 Troubleshooting

### Erreur : "API key invalid"

**Solution** :
- Vérifier que la clé est complète (sk-or-v1-... pour OpenRouter)
- Vérifier les crédits : https://openrouter.ai/credits
- Essayer Groq ou Hugging Face en backup

### Erreur : "Rate limit exceeded"

**Solution** :
- Ajouter délai entre requêtes :
  ```python
  time.sleep(3)  # Augmenter à 5 ou 10
  ```
- Utiliser modèle différent
- Attendre quelques minutes

### Erreur : "Model not found"

**Solution** :
- Vérifier nom du modèle sur https://openrouter.ai/models
- Utiliser modèle alternatif :
  ```python
  OPENROUTER_MODEL = "google/gemma-2-9b-it:free"
  ```

### OCR ne détecte pas le texte

**Solution** :
- Vérifier qualité de l'image
- Essayer preprocessing (voir Notebook 4)
- Utiliser annotations existantes si disponibles

---

## 💡 Conseils

### Pour Meilleurs Résultats

1. **Qualité des images** : Utiliser images haute résolution
2. **Batch size** : Analyser 3-5 images à la fois (éviter rate limit)
3. **Prompts** : Adapter les prompts à votre usage
4. **Délais** : Ajouter `time.sleep(2)` entre requêtes

### Optimisation des Coûts

OpenRouter gratuit : 
- `google/gemma-2-9b-it:free` : 50k tokens/jour
- `meta-llama/llama-3.2-3b-instruct:free` : 100k tokens/jour

**Estimation** :
- 1 analyse complète ≈ 500-1000 tokens
- Budget journalier ≈ 50-100 images

---

## 📚 Ressources

**OpenRouter** :
- Dashboard : https://openrouter.ai/
- Modèles : https://openrouter.ai/models
- Docs : https://openrouter.ai/docs

**Groq** :
- Console : https://console.groq.com
- Docs : https://console.groq.com/docs

**Hugging Face** :
- Modèles : https://huggingface.co/models
- Tokens : https://huggingface.co/settings/tokens

---

## ✅ Checklist Avant Exécution

- [ ] API key configurée dans le notebook
- [ ] `USE_OPENROUTER = True` (ou autre option)
- [ ] Chemins `DATASET_PATH` et `ANNOTATIONS_PATH` corrects
- [ ] Google Drive monté
- [ ] Crédits API disponibles

---

## 🎉 Résultat Final

Vous obtiendrez :

✅ **Rapport HTML professionnel** avec analyses détaillées  
✅ **Fichier JSON** avec toutes les données  
✅ **Compréhension complète** de chaque calligraphie  
✅ **Contexte historique** et artistique  
✅ **Traductions** et significations  

**Temps d'exécution** : 5-10 minutes pour 3 images

---

**Questions ?** Voir `LLM_API_OPTIONS.md` pour comparatif détaillé des options.

**Prêt ?** Ouvrez le notebook et collez votre API key ! 🚀
