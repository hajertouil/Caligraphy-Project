# 🔧 Correction des Commandes Kraken

## ❌ Erreur Rencontrée

```bash
Error: No such option: --report (Possible options: --epochs, --no-reorder, --reorder)
```

## ✅ Solution Appliquée

Les notebooks ont été corrigés avec les **bonnes options Kraken** :

### Commandes Corrigées

#### 1. Pour l'Entraînement

**❌ AVANT (incorrect)** :
```bash
ketos train \
  --output model.mlmodel \
  --report report.txt \      # ❌ N'existe pas
  --workers 4 \              # ❌ N'existe pas
  ...
```

**✅ APRÈS (correct)** :
```bash
ketos train \
  -o model.mlmodel \         # ✅ Utiliser -o au lieu de --output
  --device cuda \
  --augment \
  --epochs 50 \
  --lag 10 \
  --min-epochs 20 \
  --quit early \
  --optimizer Adam \
  --lrate 0.0003 \
  -f alto \
  -t train.txt \
  -e val.txt \
  2>&1 | tee training.log    # ✅ Logs sauvegardés avec tee
```

#### 2. Pour l'Évaluation

**❌ AVANT (incorrect)** :
```bash
ketos test \
  -m model.mlmodel \
  -f alto \
  -e val.txt                 # ❌ -e est pour l'entraînement
```

**✅ APRÈS (correct)** :
```bash
ketos test \
  -m model.mlmodel \
  -f alto \
  val.txt \                  # ✅ Fichier directement (pas -e)
  2>&1 | tee eval.log
```

---

## 📝 Options Kraken Valides

### ketos train (Options principales)

```bash
# Options de base
-o, --output PATH          # Chemin du modèle de sortie
-f, --format-type TEXT     # Format GT (alto, page, xml)
-t, --training-files PATH  # Liste fichiers training
-e, --evaluation-files PATH # Liste fichiers validation

# Optimisation
--epochs INTEGER           # Nombre d'epochs (défaut: 100)
--min-epochs INTEGER       # Minimum epochs avant early stop
--lag INTEGER              # Patience early stopping
--quit [early|fixed]       # Mode arrêt (early ou epochs fixes)

# Learning rate
--lrate FLOAT              # Learning rate (défaut: 0.0001)
--optimizer [Adam|...]     # Optimizer

# Hardware
--device [cpu|cuda]        # Utiliser GPU ou CPU

# Augmentation
--augment                  # Activer data augmentation
--no-reorder / --reorder   # Réordonnancement des exemples
```

### ketos test (Options)

```bash
ketos test [OPTIONS] MODEL [TEST_FILES]...

# Options
-m, --model PATH           # Chemin du modèle (ou directement)
-f, --format-type TEXT     # Format (alto, page, xml)
--device [cpu|cuda]        # GPU ou CPU

# Exemple correct
ketos test -m model.mlmodel -f alto test_files.txt
# ou
ketos test model.mlmodel test_files.txt
```

---

## 🔄 Notebooks Mis à Jour

Les fichiers suivants ont été corrigés :

### Notebook 05_Kraken_OCR_Training.ipynb

**Modifications** :

1. **Entraînement modèle base** :
```python
!ketos train \
  -o {OUTPUT_PATH}/kraken_base.mlmodel \
  --device cuda \
  --augment \
  --epochs 50 \
  --lag 10 \
  --min-epochs 20 \
  --quit early \
  --optimizer Adam \
  --lrate 0.0003 \
  -f alto \
  -t {train_list} \
  -e {val_list} \
  2>&1 | tee {OUTPUT_PATH}/kraken_base_training.log
```

2. **Entraînement modèle preprocessing** :
```python
!ketos train \
  -o {OUTPUT_PATH}/kraken_preprocessed.mlmodel \
  --device cuda \
  --augment \
  --epochs 50 \
  --lag 10 \
  --min-epochs 20 \
  --quit early \
  --optimizer Adam \
  --lrate 0.0003 \
  -f alto \
  -t {train_list_prep} \
  -e {val_list_prep} \
  2>&1 | tee {OUTPUT_PATH}/kraken_prep_training.log
```

3. **Évaluation** :
```python
# Base
!ketos test \
  -m {OUTPUT_PATH}/kraken_base.mlmodel \
  -f alto \
  {val_list} \
  2>&1 | tee {OUTPUT_PATH}/eval_base.txt

# Preprocessing
!ketos test \
  -m {OUTPUT_PATH}/kraken_preprocessed.mlmodel \
  -f alto \
  {val_list_prep} \
  2>&1 | tee {OUTPUT_PATH}/eval_prep.txt
```

---

## 📊 Fichiers de Logs Générés

Au lieu de `--report`, les logs sont maintenant sauvegardés avec `tee` :

```
kraken_output/
├── kraken_base.mlmodel              # Modèle
├── kraken_preprocessed.mlmodel      # Modèle
├── kraken_base_training.log         # ✅ Logs entraînement (nouveau)
├── kraken_prep_training.log         # ✅ Logs entraînement (nouveau)
├── eval_base.txt                    # ✅ Logs évaluation
└── eval_prep.txt                    # ✅ Logs évaluation
```

---

## 🚀 Comment Réexécuter

### Étape 1 : Recharger le Notebook

```python
# 1. Recharger le notebook 05 dans Colab
# 2. Runtime → Restart runtime (pour nettoyer)
# 3. Réexécuter toutes les cellules
```

### Étape 2 : Vérifier la Commande

La commande correcte s'affichera maintenant :

```bash
🚀 ENTRAÎNEMENT KRAKEN - SANS PREPROCESSING
======================================================================

ketos train -o /content/drive/MyDrive/kraken_output/kraken_base.mlmodel \
  --device cuda \
  --augment \
  --epochs 50 \
  --lag 10 \
  --min-epochs 20 \
  --quit early \
  --optimizer Adam \
  --lrate 0.0003 \
  -f alto \
  -t /content/kraken_work/train.txt \
  -e /content/kraken_work/val.txt

# Training démarre...
```

---

## 🔍 Vérifier Version Kraken

Pour voir les options disponibles :

```bash
# Aide complète
!ketos train --help

# Version
!ketos --version
```

---

## ✅ Résumé des Changements

| Ancien | Nouveau | Raison |
|--------|---------|--------|
| `--output` | `-o` | Format court standard |
| `--report report.txt` | `2>&1 \| tee log.txt` | Option n'existe pas |
| `--workers 4` | *supprimé* | Option n'existe pas |
| `-e val.txt` (test) | `val.txt` | Fichier direct pour test |

---

## 🎯 Actions à Faire

1. **Recharger le notebook** dans Colab
2. **Réexécuter** toutes les cellules
3. **Vérifier** que l'entraînement démarre correctement
4. **Logs** seront dans les fichiers `.log`

---

**Les notebooks sont maintenant corrigés et prêts ! ✅**

Si vous rencontrez d'autres erreurs Kraken, consultez :
- `ketos train --help`
- https://kraken.re/master/ketos.html
