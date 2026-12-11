import pandas as pd

# On lit le fichier CSV
df = pd.read_csv("train.csv")

# Nombre de lignes et de colonnes
print(df.shape)

# Les 5 premières lignes
print(df.head())

# Nombre de valeurs manquantes par colonne
print(df.isnull().sum())

# Colonnes texte : on remplace les cases vides par la valeur la plus fréquente
for col in ["Gender", "Married", "Dependents", "Self_Employed"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# Colonnes nombres : on remplace par la médiane
for col in ["LoanAmount", "Loan_Amount_Term", "Credit_History"]:
    df[col] = df[col].fillna(df[col].median())

# Vérification : tout doit être à 0
print(df.isnull().sum())
# Doublons : lignes identiques
print("Doublons :", df.duplicated().sum())

# Doublons sur l'identifiant du client
print("Loan_ID en double :", df["Loan_ID"].duplicated().sum())

# Résumé des colonnes numériques (min, max, moyenne...)
print(df.describe())
import sqlite3

# On crée (ou ouvre) une base de données SQLite
conn = sqlite3.connect("loans.db")

# On envoie le tableau nettoyé dans la base, dans une table "loans"
df.to_sql("loans", conn, if_exists="replace", index=False)
import sqlite3

conn = sqlite3.connect("loans.db")
df.to_sql("loans", conn, if_exists="replace", index=False)

# Taux d'accord selon l'historique de crédit
requete1 = """
SELECT Credit_History,
       COUNT(*) AS nombre,
       ROUND(100.0 * SUM(CASE WHEN Loan_Status = 'Y' THEN 1 ELSE 0 END) / COUNT(*), 1) AS taux_accord_pct
FROM loans
GROUP BY Credit_History
"""
print(pd.read_sql(requete1, conn))

# Taux d'accord selon la zone
requete2 = """
SELECT Property_Area,
       COUNT(*) AS nombre,
       ROUND(100.0 * SUM(CASE WHEN Loan_Status = 'Y' THEN 1 ELSE 0 END) / COUNT(*), 1) AS taux_accord_pct
FROM loans
GROUP BY Property_Area
"""
print(pd.read_sql(requete2, conn))
# Revenu moyen selon l'accord du prêt
requete3 = """
SELECT Loan_Status,
       ROUND(AVG(ApplicantIncome), 0) AS revenu_moyen,
       ROUND(AVG(LoanAmount), 0) AS montant_moyen
FROM loans
GROUP BY Loan_Status
"""
print(pd.read_sql(requete3, conn))

# Taux d'accord selon le niveau d'études
requete4 = """
SELECT Education,
       COUNT(*) AS nombre,
       ROUND(100.0 * SUM(CASE WHEN Loan_Status = 'Y' THEN 1 ELSE 0 END) / COUNT(*), 1) AS taux_accord_pct
FROM loans
GROUP BY Education
"""
print(pd.read_sql(requete4, conn))
# Export des données nettoyées
df.to_csv("loans_clean.csv", index=False)

# Taux d'accord par historique de crédit
pd.read_sql(requete1, conn).to_csv("taux_credit_history.csv", index=False)

# Taux d'accord par zone
pd.read_sql(requete2, conn).to_csv("taux_zone.csv", index=False)

# Taux d'accord par niveau d'études
pd.read_sql(requete4, conn).to_csv("taux_education.csv", index=False)
conn.close()