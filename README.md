[README.md](https://github.com/user-attachments/files/23023551/README.md)

# Fraud Detection App

**Langue :** Français  
**Auteur :** Walid Chajari (Great Doun's Workspace)  
**Résumé :** Application Streamlit permettant de détecter des transactions frauduleuses à partir d'un modèle entraîné (`fraud_detection_model.pkl`). L'interface supporte l'ajout manuel de transactions et l'import CSV.

---

## 🚀 Aperçu rapide

- Application web construite avec **Streamlit**.
- Charge un modèle **joblib** (`fraud_detection_model.pkl`) pour effectuer des prédictions binaires :
  - `1` → **Frauduleuse** (⚠️)
  - `0` → **Légitime** (✅)
- Entrées prises en charge :
  - Ajout manuel d'une transaction (formulaire).
  - Upload d'un fichier CSV contenant plusieurs transactions.
- Colonnes attendues dans le CSV (ordre non strict mais noms obligatoires) :
  - `type` — type de transaction (ex : `CASH_OUT`, `PAYMENT`, `TRANSFER`, `DEBIT`)
  - `amount` — montant de la transaction (nombre)
  - `oldbalanceOrg` — solde d'origine de l'expéditeur (nombre)
  - `newbalanceOrig` — nouveau solde de l'expéditeur (nombre)
  - `oldbalanceDest` — solde d'origine du destinataire (nombre)
  - `newbalanceDest` — nouveau solde du destinataire (nombre)

---

## 🧰 Prérequis

- Python 3.8+  
- Packages (exemples) :
  - streamlit
  - pandas
  - joblib
  - scikit-learn (si vous voulez réentraîner)

Installer les dépendances (exemple) :
```bash
python -m pip install streamlit pandas joblib scikit-learn
```

---

## 📁 Structure du dépôt (suggestion)

```
.
├── Fraud_deduction.py        # Application Streamlit (interface)
├── fraud_detection_model.pkl # Modèle entraîné (joblib)
├── analys_modul.ipynb        # Notebook d'analyse / entraînement (optionnel)
├── README.md                 # Ce fichier
├── requirements.txt          # (optionnel) dépendances
└── .gitignore
```

---

## ▶️ Lancer l'application

Placez `fraud_detection_model.pkl` dans le même dossier que `Fraud_deduction.py`, puis lancez :

```bash
streamlit run Fraud_deduction.py
```

L'interface s'ouvrira automatiquement dans votre navigateur (généralement `http://localhost:8501`).

---

## 📥 Exemple de CSV

Créez un fichier `transactions.csv` avec l'en-tête suivant :

```csv
type,amount,oldbalanceOrg,newbalanceOrig,oldbalanceDest,newbalanceDest
TRANSFER,500.0,1000.0,500.0,200.0,700.0
PAYMENT,100.0,300.0,200.0,50.0,150.0
CASH_OUT,700.0,800.0,100.0,0.0,700.0
```

Puis importez-le via l'option *Upload CSV* dans l'application.

---

## 🧾 Résultats & Interprétation

- Après avoir cliqué sur **Lancer la détection**, la table affichera une colonne `Prédiction` :
  - `⚠️ Frauduleuse` pour les transactions détectées comme fraude (1).
  - `✅ Légitime` pour les transactions non suspectes (0).

---

## 🔁 Réentraîner le modèle (guide rapide)

Le dépôt contient `analys_modul.ipynb` (notebook) — utilisez-le pour :
1. Charger et nettoyer vos données historiques.
2. Préparer features (one-hot encoding du `type`, normalisation éventuelle…).
3. Entraîner un classifieur (ex. `RandomForestClassifier`).
4. Évaluer (precision, recall, f1-score, AUC).
5. Sauvegarder le modèle :
```python
import joblib
joblib.dump(clf, "fraud_detection_model.pkl")
```

---

## ✅ Améliorations possibles

- Ajouter un endpoint API (FastAPI / Flask) pour intégration système.
- Enrichir les features temporelles (heures, jours), agrégation par utilisateur.
- Entraînement en ligne et mise à jour du modèle.
- Ajout d'un pipeline de préprocessing identique à l'entraînement (ex : `ColumnTransformer`) pour éviter les erreurs de format.

---

## ⚠️ Remarques de sécurité & éthique

- Ne partagez **pas** de données réelles sensibles (numéros de comptes, informations personnelles) dans des dépôts publics.
- Anonymisez / pseudonymisez les données avant partage.
- Évaluez le modèle pour éviter les faux positifs coûteux.

---

## Licence & Contact

- Licence : à définir (MIT recommandé pour open-source simple).
- Contact : walidchajari02@gmail.com

---

Merci — si tu veux, je peux :
- Générer automatiquement un `requirements.txt`.
- Ajouter un `Dockerfile` pour containeriser l'app.
- Écrire un script de test unitaire pour vérifier le format CSV.
