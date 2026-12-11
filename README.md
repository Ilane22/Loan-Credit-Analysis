# Loan Credit Analysis

[Français](#français) | [English](#english)

---

## Français

### Objectif
Répondre à la question : *« Quels profils de clients obtiennent le plus souvent leur crédit ? »*

### Données
- Jeu de données public **Loan Prediction** (Kaggle) : 614 demandes de prêt immobilier
- 13 colonnes : genre, situation familiale, niveau d'études, revenus, montant du prêt, historique de crédit, zone du logement, décision (accordé / refusé)

### Méthodologie
1. **Nettoyage avec Python (pandas)**
   - 149 valeurs manquantes traitées : valeur la plus fréquente pour les colonnes texte, médiane pour les colonnes numériques
   - Vérification des doublons (aucun)
2. **Stockage dans une base SQLite** (`loans.db`)
3. **Analyse avec des requêtes SQL** : taux d'accord selon l'historique de crédit, la zone et le niveau d'études
4. **Export en CSV et dashboard Power BI** avec filtres (genre, situation familiale, travailleur indépendant)

### Résultats

| Critère | Taux d'accord |
|---|---|
| Ensemble des demandes | 68,7 % |
| Bon historique de crédit | 79,0 % |
| Pas de bon historique de crédit | 7,9 % |
| Diplômé | 70,8 % |
| Non diplômé | 61,2 % |
| Zone semi-urbaine | 76,8 % |
| Zone urbaine | 65,8 % |
| Zone rurale | 61,5 % |

![Dashboard](dashboard.png)

### Conclusions
- **L'historique de crédit est le critère le plus important** : avec un bon historique, 79 % des prêts sont accordés, contre moins de 8 % sans.
- Les diplômés obtiennent un peu plus souvent leur prêt (+9,6 points).
- Les demandes en zone semi-urbaine sont les plus acceptées.
- Le revenu moyen est presque le même entre prêts accordés et refusés (≈ 5 400) : le revenu seul n'explique pas la décision.

### Limites
- Petit échantillon (614 demandes).
- Les valeurs manquantes ont été remplacées, ce qui peut légèrement modifier les résultats.
- Ce sont des corrélations : elles ne prouvent pas qu'un critère *cause* la décision.

### Technologies
Python, pandas, SQLite, SQL, Power BI

### Fichiers
- `main.py` : nettoyage, création de la base SQLite et requêtes SQL
- `train.csv` : données brutes
- `loans_clean.csv` : données nettoyées
- `loans.db` : base de données SQLite
- `taux_credit_history.csv`, `taux_zone.csv`, `taux_education.csv` : résultats des requêtes
- `dashboard.pbix` : dashboard Power BI

---

## English

### Goal
Answer the question: *"Which customer profiles are most likely to get their loan approved?"*

### Data
- Public **Loan Prediction** dataset (Kaggle): 614 home loan applications
- 13 columns: gender, marital status, education, income, loan amount, credit history, property area, decision (approved / rejected)

### Methodology
1. **Data cleaning with Python (pandas)**
   - 149 missing values handled: most frequent value for text columns, median for numeric columns
   - Duplicate check (none found)
2. **Storage in a SQLite database** (`loans.db`)
3. **Analysis with SQL queries**: approval rate by credit history, property area and education
4. **Export to CSV and a Power BI dashboard** with filters (gender, marital status, self-employed)

### Results

| Criterion | Approval rate |
|---|---|
| All applications | 68.7% |
| Good credit history | 79.0% |
| No good credit history | 7.9% |
| Graduate | 70.8% |
| Not graduate | 61.2% |
| Semi-urban area | 76.8% |
| Urban area | 65.8% |
| Rural area | 61.5% |

![Dashboard](dashboard.png)

### Conclusions
- **Credit history is by far the most important factor**: with a good history, 79% of loans are approved, versus less than 8% without one.
- Graduates are approved slightly more often (+9.6 points).
- Applications in semi-urban areas have the highest approval rate.
- Average income is almost the same for approved and rejected loans (≈ 5,400): income alone does not explain the decision.

### Limitations
- Small sample (614 applications).
- Missing values were filled in, which may slightly affect the results.
- These are correlations: they do not prove that a criterion *causes* the decision.

### Technologies
Python, pandas, SQLite, SQL, Power BI

### Files
- `main.py`: data cleaning, SQLite database creation and SQL queries
- `train.csv`: raw data
- `loans_clean.csv`: cleaned data
- `loans.db`: SQLite database
- `taux_credit_history.csv`, `taux_zone.csv`, `taux_education.csv`: query results
- `dashboard.pbix`: Power BI dashboard
