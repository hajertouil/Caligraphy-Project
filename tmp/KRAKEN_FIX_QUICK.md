# ⚡ Correction Rapide - Erreur Kraken

## ❌ Erreur Rencontrée
```
Error: No such option: --report (Possible options: --epochs, --no-reorder, --reorder)
```

## ✅ Solution Appliquée

Le **Notebook 05_Kraken_OCR_Training.ipynb** a été **corrigé automatiquement**.

### Changements :

| Avant (❌) | Après (✅) |
|-----------|----------|
| `--output model.mlmodel` | `-o model.mlmodel` |
| `--report report.txt` | `2>&1 \| tee log.txt` |
| `--workers 4` | *supprimé* |
| `ketos test -e val.txt` | `ketos test val.txt` |

---

## 🚀 Actions à Faire

### 1. Recharger le Notebook

```python
# Dans Google Colab :
1. File → Save a copy in Drive (sauvegarde)
2. Runtime → Restart runtime
3. Recharger le notebook corrigé depuis GitHub/workspace
```

### 2. Réexécuter

```python
# Exécuter toutes les cellules depuis le début
Runtime → Run all

# Ou exécuter cellule par cellule avec Shift+Enter
```

### 3. Vérifier les Logs

Les logs seront maintenant sauvegardés dans :
```
/content/drive/MyDrive/kraken_output/
├── kraken_base_training.log      # ✅ Nouveau
├── kraken_prep_training.log      # ✅ Nouveau
├── eval_base.txt
└── eval_prep.txt
```

---

## 📋 Commandes Correctes

### Entraînement Base
```bash
ketos train \
  -o /path/to/kraken_base.mlmodel \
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
  2>&1 | tee training.log
```

### Entraînement Preprocessing
```bash
ketos train \
  -o /path/to/kraken_preprocessed.mlmodel \
  --device cuda \
  --augment \
  --epochs 50 \
  --lag 10 \
  --min-epochs 20 \
  --quit early \
  --optimizer Adam \
  --lrate 0.0003 \
  -f alto \
  -t train_prep.txt \
  -e val_prep.txt \
  2>&1 | tee training_prep.log
```

### Évaluation
```bash
# Base
ketos test \
  -m kraken_base.mlmodel \
  -f alto \
  val.txt \
  2>&1 | tee eval_base.txt

# Preprocessing
ketos test \
  -m kraken_preprocessed.mlmodel \
  -f alto \
  val_prep.txt \
  2>&1 | tee eval_prep.txt
```

---

## 🔍 Vérification

Pour voir toutes les options disponibles :

```bash
# Aide
!ketos train --help

# Version Kraken
!ketos --version
```

---

## ✅ Checklist

- [x] Notebook corrigé automatiquement
- [ ] Recharger le notebook dans Colab
- [ ] Redémarrer le runtime
- [ ] Réexécuter toutes les cellules
- [ ] Vérifier que l'entraînement démarre
- [ ] Logs sauvegardés correctement

---

## 📞 Si Problème Persiste

1. **Vérifier version Kraken** :
   ```bash
   !pip show kraken
   ```

2. **Réinstaller Kraken** :
   ```bash
   !pip install --upgrade kraken
   ```

3. **Consulter la doc** :
   - https://kraken.re/master/ketos.html

---

**Le notebook est maintenant prêt ! Vous pouvez réexécuter.** ✅
