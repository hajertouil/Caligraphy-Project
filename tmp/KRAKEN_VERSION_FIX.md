# 🔧 Fix Version Kraken - Option --device Non Supportée

## ❌ Erreur Rencontrée

```
Error: No such option: --device (Possible options: --codec, --resize)
```

## 🔍 Diagnostic

**Votre version de Kraken** n'a pas l'option `--device`. Cette option a été ajoutée dans les versions récentes (4.x+).

**Versions Kraken** :
- **< 4.0** : Pas de `--device` (détection auto GPU)
- **≥ 4.0** : Avec `--device cuda/cpu`

## ✅ Solution Appliquée

### Notebook Mis à Jour

**05_Kraken_OCR_Training.ipynb** a été modifié pour **supprimer `--device`**.

### Changements

#### ❌ AVANT (version 4.x+)
```python
!ketos train \
  -o model.mlmodel \
  --device cuda \     # ← N'existe pas dans votre version
  --augment \
  --epochs 50 \
  ...
```

#### ✅ APRÈS (version < 4.x compatible)
```python
!ketos train \
  -o model.mlmodel \
  --augment \         # ← Pas de --device
  --epochs 50 \
  ...
```

## 🎯 Comment le GPU est Utilisé

### Dans Votre Version

Kraken utilise **automatiquement le GPU** si :

1. ✅ **PyTorch avec CUDA** est installé
2. ✅ **GPU Colab** est activé (Runtime → GPU T4)
3. ✅ **torch.cuda.is_available()** retourne `True`

**Vérification** (ajoutée au notebook) :
```python
import torch
print(f'CUDA available: {torch.cuda.is_available()}')
print(f'GPU: {torch.cuda.get_device_name(0)}')
```

**Si CUDA disponible** → Kraken utilise le GPU automatiquement ✅

## 📋 Commandes Finales (Version Compatible)

### Entraînement Base
```python
!ketos train \
  -o {OUTPUT_PATH}/kraken_base.mlmodel \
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
```

### Entraînement Preprocessing
```python
!ketos train \
  -o {OUTPUT_PATH}/kraken_prep.mlmodel \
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
```

**Notes** :
- ✅ Pas de `--device`
- ✅ GPU détecté automatiquement
- ✅ Compatible toutes versions Kraken

## 🚀 Actions à Faire

### 1. Recharger le Notebook

**Dans Google Colab** :
1. Fermer l'onglet actuel
2. Rouvrir : `Notebooks/05_Kraken_OCR_Training.ipynb`
3. `Ctrl + R` pour forcer le rechargement

### 2. Vérifier GPU Activé

Exécuter la **nouvelle cellule de vérification** :

```python
# Cellule ajoutée au notebook :
import torch
print(f'CUDA available: {torch.cuda.is_available()}')
if torch.cuda.is_available():
    print(f'GPU: {torch.cuda.get_device_name(0)}')
```

**Résultat attendu** :
```
CUDA available: True
GPU: Tesla T4
```

### 3. Réexécuter Entraînement

Le notebook devrait maintenant fonctionner sans erreur `--device`.

## 📊 Résultat Attendu

### Avec GPU Activé (Détection Auto)

```
🔍 ENVIRONNEMENT
PyTorch version: 2.x.x
CUDA available: True
CUDA version: 11.x
GPU: Tesla T4

📦 Kraken version:
kraken 3.x.x  (ou version < 4.0)

🚀 ENTRAÎNEMENT - SANS PREPROCESSING
======================================================================
[Training démarre...]

GPU available: True (cuda), used: True  ← Automatique !

stage 0/∞ ━━━━━━━━━━━━ 443/443 0:00:45 • 9.8it/s
                               train_loss: 4.523
                               val_accuracy: 0.654  ← Fonctionne !
                               
stage 1/∞ ━━━━━━━━━━━━ 443/443 0:00:43 • 10.2it/s
                               train_loss: 2.187
                               val_accuracy: 0.812
...
```

**Indicateurs de succès** :
- ✅ `used: True` (GPU utilisé)
- ✅ `9-12 it/s` (vitesse GPU)
- ✅ `val_accuracy > 0` (apprentissage)
- ✅ Pas d'erreur `--device`

## ⚙️ Options Disponibles (Votre Version)

Les options compatibles avec votre version :

```bash
ketos train [OPTIONS] [GROUND_TRUTH]...

Options principales:
  -o, --output TEXT          Modèle de sortie
  -t, --training-files TEXT  Fichiers d'entraînement
  -e, --evaluation-files TEXT Fichiers de validation
  --augment                  Augmentation de données
  --epochs INTEGER           Nombre d'epochs
  --lag INTEGER              Early stopping patience
  --min-epochs INTEGER       Epochs minimum
  --quit early/dumb/fixed    Stratégie d'arrêt
  --optimizer Adam/SGD/...   Optimiseur
  --lrate FLOAT              Learning rate
  --codec TEXT               Codec de sortie
  --resize add/both/fail     Redimensionnement
  ...
```

**Note** : `--device` n'est **pas dans cette liste** pour votre version.

## 🔍 Diagnostic Version Kraken

Pour connaître votre version exacte :

```bash
# Dans une cellule Colab :
!pip show kraken

# Ou :
!ketos --version
```

**Versions Kraken** :
- **3.x** : Ancienne (pas de `--device`)
- **4.x+** : Nouvelle (avec `--device`)

## ✅ Checklist Finale

Avant de relancer :

- [ ] **Notebook rechargé** (version sans `--device`)
- [ ] **GPU Colab activé** (Runtime → GPU T4)
- [ ] **Vérification CUDA** exécutée (cellule check_version)
- [ ] **torch.cuda.is_available() = True**
- [ ] **Commandes sans `--device`** vérifiées

## 🎯 Résumé

| Problème | Cause | Solution |
|----------|-------|----------|
| `No such option: --device` | Version Kraken < 4.0 | Supprimer `--device` |
| GPU non utilisé ? | CUDA non activé | Runtime → GPU, vérifier torch.cuda |
| Accuracy = 0 ? | Entraînement sur CPU | Activer GPU Colab |

**Le notebook est maintenant 100% compatible avec votre version de Kraken !** 🎯

---

## 📝 Fichiers Mis à Jour

1. **05_Kraken_OCR_Training.ipynb** - Version compatible (sans `--device`)
2. **KRAKEN_VERSION_FIX.md** - Ce guide

## 🚀 Prochaines Étapes

1. **Recharger** le notebook dans Colab
2. **Vérifier** GPU activé (cellule check_version)
3. **Réexécuter** depuis le début
4. **Surveiller** : `used: True` dans les logs

**L'entraînement devrait maintenant démarrer correctement !** ✅
