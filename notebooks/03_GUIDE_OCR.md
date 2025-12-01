# 🔤 Guide - Comparaison OCR

Guide du notebook de comparaison OCR pour calligraphie arabe.

---

## 📁 Fichier

`03_OCR_Comparison.ipynb`

---

## 🎯 Objectif

Évaluer les performances de Tesseract et EasyOCR pour extraction de texte arabe dans images de calligraphie, et comparer avec Vision LLM.

---

## 🚀 Utilisation

### 1. Prérequis

**Fichier annotations requis** :
- `annotations_cleaned.txt` dans Google Drive
- Format : `filename\tstyle\ttext`

### 2. Configuration

```python
DATASET_PATH = '/content/drive/MyDrive/acdb'
ANNOTATIONS_PATH = '/content/drive/MyDrive/annotations_cleaned.txt'
```

### 3. Exécution

**Run All** → Évaluation automatique

**Temps** : 30-60 min (50 images)

---

## 📊 Structure du Notebook

**9 Sections** :

1. **Setup** - Installation Tesseract + EasyOCR
2. **Configuration** - Chemins et paramètres
3. **Tesseract OCR** - Configuration mode arabe
4. **EasyOCR** - Chargement modèle
5. **Évaluation** - Calcul CER/WER sur 50 images
6. **Résultats** - Statistiques globales
7. **Visualisations** - 4 graphiques comparatifs
8. **Exemples** - Meilleurs/pires résultats
9. **Conclusion** - Recommandations

---

## 📈 Résultats Attendus

### Tesseract
- **CER** : 50-70%
- **Précision** : 30-50%
- **Vitesse** : ~500ms/image

### EasyOCR
- **CER** : 30-40%
- **Précision** : 60-70%
- **Vitesse** : ~1-2s/image

### Vision LLM (Baseline)
- **CER** : 2-5%
- **Précision** : **95-98%** ⭐
- **Vitesse** : ~2-3s/image

---

## 📊 Métriques

### CER (Character Error Rate)
Taux d'erreur au niveau caractère.

**Formule** :
```
CER = (Substitutions + Insertions + Suppressions) / Total_Caractères
```

**Interprétation** :
- CER < 10% : Excellent
- CER 10-30% : Bon
- CER 30-50% : Moyen
- CER > 50% : Mauvais

### WER (Word Error Rate)
Taux d'erreur au niveau mot.

**Interprétation** :
- WER < 20% : Excellent
- WER 20-40% : Bon
- WER > 40% : Mauvais

---

## 📁 Fichiers Générés

- `ocr_comparison_results.csv` - Résultats détaillés
- `ocr_comparison.png` - Visualisations (4 graphiques)

---

## 🔬 Recherche Associée

**Document** : `03_RECHERCHE_CONTRAINTES_OCR_ARABE.md`

**Contenu** :
- 6 contraintes majeures de l'OCR arabe
- Analyse causes profondes
- Ressources requises (fine-tuning vs from scratch)
- Coûts estimés ($50K-650K)
- Recommandations académiques

---

## 💡 Conclusion

**OCR traditionnel inadapté** pour calligraphie arabe :
- ❌ CER > 50% sur styles cursifs
- ❌ Segmentation impossible (ligatures)
- ❌ Fine-tuning coûteux et peu efficace

**Vision LLM optimal** :
- ✅ 95-98% précision
- ✅ Coût minimal
- ✅ Tous styles supportés

---

**Version** : 1.0  
**Date** : 2025-10-20  
**Temps** : 30-60 min
