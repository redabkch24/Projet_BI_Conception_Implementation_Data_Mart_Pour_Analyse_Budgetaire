# 📊 Conception et Implémentation d’un Data Mart et d’un Cube OLAP pour l’Analyse budgétaire

## 🧠 Description du projet
Ce projet de **Business Intelligence (BI)** a pour objectif de faire une analyse budgétaire à partir de **sources de données hétérogènes** (base SQL Server et fichiers CSV).  
Il couvre l’ensemble du **cycle décisionnel**, de l’intégration des données jusqu’à la visualisation analytique.

Le flux global comprend :  
1. **Conception du Data Mart** selon un **schéma en étoile**  
2. **Développement du processus ETL** avec **SSIS**  
3. **Création d’un cube OLAP** avec **SSAS**  
4. **Visualisation et analyse des KPI** dans **Power BI**

## ⚙️ Technologies utilisées
* SQL Server Management Studio (SSMS)
* SQL Server Data Tools (SSDT)
* SSIS (SQL Server Integration Services)
* SSAS (SQL Server Analysis Services)
* Power BI
* Python

## 🧱 Type de Data Mart
Data Mart dépendant, orienté sur le thème budgétaire, basé sur un modèle en étoile (FactBudget, DimCategory, DimDepartment, DimTime)

## 🌟 Résultats
* Pipeline complet ETL → Data Mart → Cube OLAP → Power BI
* Production d’indicateurs clés de performance (KPI) pertinents
* Tableau de bord interactif pour l’aide à la décision
