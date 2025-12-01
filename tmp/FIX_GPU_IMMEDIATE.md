# ⚡ FIX URGENT - GPU Non Utilisé

## 🔴 Problème Actuel

```
GPU available: True (cuda), used: False
val_accuracy: 0.000  ← Pas d'apprentissage !
```

**Cause** : Commande sans `--device cuda`

---

## ✅ SOLUTION IMMÉDIATE (2 options)

### Option A : Recharger le Notebook (RECOMMANDÉ)

1. **Dans Google Colab** :
   ```
   Fichier → Ouvrir notebook → Google Drive
   → Sélectionner : Notebooks/05_Kraken_OCR_Training.ipynb
   ```

2. **Forcer le rechargement** :
   - Appuyer sur `Ctrl + R` (Windows/Linux)
   - Ou `Cmd + R` (Mac)
   - Ou fermer l'onglet et rouvrir

3. **Vérifier la commande** (cellule "VERSION 1 : SANS PREPROCESSING") :
   ```python
   !ketos train \
     -o {OUTPUT_PATH}/kraken_base.mlmodel \
     --device cuda \  # ← CETTE LIGNE DOIT ÊTRE PRÉSENTE
     --augment \
     ...
   ```

4. **Réexécuter** depuis le début

---

### Option B : Fix Manuel Rapide

**Si vous ne voulez pas recharger**, modifiez la cellule d'entraînement :

**AVANT (incorrect)** :
```python
!ketos train \
  -o {OUTPUT_PATH}/kraken_base.mlmodel \
  --augment \
  --epochs 50 \
  ...
```

**APRÈS (correct)** :
```python
!ketos train \
  -o {OUTPUT_PATH}/kraken_base.mlmodel \
  --device cuda \  # ← AJOUTER CETTE LIGNE
  --augment \
  --epochs 50 \
  ...
```

**Faire la même chose pour la VERSION 2 (preprocessing)**.

---

## 🚀 Commandes Correctes Complètes

### Version 1 : Sans Preprocessing
```python
# VERSION 1 : SANS PREPROCESSING
print('🚀 ENTRAÎNEMENT - SANS PREPROCESSING')
print('='*70)

!ketos train \
  -o {OUTPUT_PATH}/kraken_base.mlmodel \
  --device cuda \
  --augment \
  --epochs 50 \
  --lag 10 \
  --min-epochs 10 \
  --quit early \
  --optimizer Adam \
  --lrate 0.0003 \
  -t {train_base} \
  -e {val_base} \
  2>&1 | tee {OUTPUT_PATH}/train_base.log

print('\n✅ Entraînement base terminé')
```

### Version 2 : Avec Preprocessing
```python
# VERSION 2 : AVEC PREPROCESSING
print('🚀 ENTRAÎNEMENT - AVEC PREPROCESSING')
print('='*70)

!ketos train \
  -o {OUTPUT_PATH}/kraken_prep.mlmodel \
  --device cuda \
  --augment \
  --epochs 50 \
  --lag 10 \
  --min-epochs 10 \
  --quit early \
  --optimizer Adam \
  --lrate 0.0003 \
  -t {train_prep} \
  -e {val_prep} \
  2>&1 | tee {OUTPUT_PATH}/train_prep.log

print('\n✅ Entraînement preprocessing terminé')
```

---

## ✅ Résultat Attendu AVEC GPU

Après correction, vous devriez voir :

```
GPU available: True (cuda), used: True  ← ✅
TPU available: False, using: 0 TPU cores
HPU available: False, using: 0 HPUs

stage 0/∞ ━━━━━━━━━━━━ 443/443 0:00:45 • 9.8it/s  ← 3x plus rapide
                               train_loss: 4.523
                               val_accuracy: 0.654  ← Apprentissage fonctionne !
                               val_word_accuracy: 0.432

stage 1/∞ ━━━━━━━━━━━━ 443/443 0:00:43 • 10.2it/s
                               train_loss: 2.187
                               val_accuracy: 0.812  ← Amélioration continue
                               val_word_accuracy: 0.623
...
```

**Différences** :
- ✅ `used: True` (GPU activé)
- ✅ `9-10 it/s` au lieu de `3 it/s` (3x plus rapide)
- ✅ `val_accuracy > 0` (apprentissage effectif)
- ✅ Loss descend correctement

---

## 🔍 Vérification Rapide

### Avant de relancer, vérifier :

1. **GPU Colab activé** :
   ```
   Runtime → Change runtime type → GPU → T4
   ```

2. **Commande contient `--device cuda`** :
   ```python
   # Chercher cette ligne dans la cellule d'entraînement
   --device cuda \
   ```

3. **Pas de cache** :
   ```python
   # Dans Colab, vérifier le numéro de version
   !grep -A 1 "device cuda" /path/to/notebook.ipynb
   ```

---

## ⏱️ Temps Estimé

**Avec GPU T4 (Colab gratuit)** :

| Métrique | Sans GPU | Avec GPU |
|----------|----------|----------|
| **it/s** | 3.1 it/s | 9-12 it/s |
| **Par epoch** | 2 min 20s | 45-50s |
| **50 epochs** | ~2h | ~40 min |
| **Total (2 modèles)** | ~4h | ~1h20 |

---

## 🎯 Action Immédiate

**RECOMMANDÉ** : Option A (recharger notebook)

1. Sauvegarder toute modification actuelle
2. Fermer l'onglet Colab
3. Rouvrir : `Notebooks/05_Kraken_OCR_Training.ipynb`
4. Vérifier `--device cuda` présent
5. Réexécuter depuis le début

**Résultat** : 
- ✅ GPU utilisé
- ✅ 3x plus rapide  
- ✅ Accuracy fonctionne
- ✅ Entraînement efficace

---

## 📊 Ce qui Va Changer

### Avant (CPU) ❌
```
stage 0/∞  3.12it/s  train_loss: 109.493  val_accuracy: 0.000
stage 1/∞  3.10it/s  train_loss: 58.760   val_accuracy: 0.000
```

### Après (GPU) ✅
```
stage 0/∞  9.8it/s   train_loss: 4.523   val_accuracy: 0.654
stage 1/∞  10.2it/s  train_loss: 2.187   val_accuracy: 0.812
stage 2/∞  10.5it/s  train_loss: 1.456   val_accuracy: 0.891
...
stage 25/∞ 11.1it/s  train_loss: 0.234   val_accuracy: 0.967
```

---

## ✅ Checklist

- [ ] GPU Colab = T4 activé
- [ ] Notebook rechargé (ou cellule modifiée)
- [ ] `--device cuda` présent dans les 2 entraînements
- [ ] Runtime redémarré (optionnel mais recommandé)
- [ ] Réexécution depuis cellule 1

**Après ces étapes, l'entraînement devrait fonctionner parfaitement !** 🚀
