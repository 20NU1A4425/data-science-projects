# AI Career ROI Intelligence Platform 🎓💰
### End-to-End Data Analytics + Statistics + ML + BI Project | Built to Solve Real Career Decisions for Indian Students

> **Problem:** Indian students spend ₹20 Lakhs - ₹1 Crore on MS Abroad without knowing real Return on Investment (ROI), Payback Period, Salary Growth & Risk.
> **Solution:** This project collects data for 50+ Universities across 10 Countries, cleans it, models it in MySQL, applies Statistics & Machine Learning to predict ROI, and delivers Executive Dashboards in Power BI & Tableau + Personalized Recommendations for 3 Student Personas from Visakhapatnam.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)
![Tableau](https://img.shields.io/badge/Tableau%20Public-Live-green)
![ML](https://img.shields.io/badge/ML-Regression%20%7C%20Random%20Forest-purple)
![Status](https://img.shields.io/badge/Status-Phase%202%20In%20Progress-brightgreen)

---
## 📊 Live Dashboards
**Power BI Dashboard:** [Screenshot in 04-PowerBI-Dashboard/]
**Tableau Public Live Link:** https://public.tableau.com/app/profile/seeram.ruth.praisy/viz/AICareerROITracker/Dashboard1

---
## 🏗️ Project Architecture

Live APIs (Currency / Inflation) 
    ↓
Python (Requests + Pandas) - Data Collection + Cleaning
    ↓
MySQL (3 Normalized Tables + Views + Stored Procedures)
    ↓
Python (Statistics + ML) - Correlation, T-Test, Regression, Random Forest
    ↓
Power BI (4 Pages + DAX + What-If)  +  Tableau Public (What-If Simulator)
    ↓
Business Report + Personalized Recommendations


---
## 🗂️ Repository Structure

01-Data-Collection/ - Python scripts for live data + raw CSVs
02-MySQL-Database/ - Schema, 3 Tables, Views, Stored Procedures, Queries
03-Python-Analysis-ML/ - Cleaning, Statistics, ML Models, Evaluation
04-PowerBI-Dashboard/ - PBIX + Screenshots + DAX Measures
05-Tableau-Dashboard/ - Tableau Workbook + Screenshots
06-Report-and-Documentation/ - 15-Page PDF Report + Step-wise Docs + Interview Q&A


---
## ✨ Key Features - What Makes This Ultimate?
1.  **50+ Universities, 10 Countries, 2023-2026 Data:** Not a toy dataset.
2.  **3-Table Normalized MySQL DB:** universities, costs, outcomes with Foreign Keys & Joins.
3.  **Statistical Rigor:** Correlation, Hypothesis Testing (T-Test), Confidence Intervals, Outlier Analysis.
4.  **ML Forecasting:** Linear Regression for 5-Year Salary Prediction + Random Forest for ROI Category (High/Medium/Low) with R2 & MAE.
5.  **What-If Simulator:** Change Budget / Country / Scholarship -> ROI Changes Instantly.
6.  **3 Student Personas (Vizag):** Fresher (15L), Working Professional (30L), Scholarship Seeker - Personalized Recommendation.
7.  **Risk & Sensitivity Analysis:** What if Visa Rejected? What if INR Falls 10%? What if No Scholarship?

---
## 🛠️ Tech Stack
- **Languages:** Python, SQL, DAX
- **Libraries:** Pandas, NumPy, Scikit-Learn, SciPy, Matplotlib, Requests
- **Database:** MySQL 8.0
- **BI Tools:** Power BI, Tableau Public
- **Tools:** Google Colab, GitHub, Excel

---
## 📈 Key Findings (Phase 1 - Preview)
- **Highest ROI:** TU Munich, Germany - 1150% ROI, Payback 4.8 Months
- **Best for Low Budget:** Germany (Low Tuition + High Salary)
- **Best for High Budget:** USA (MIT, CMU) - High Cost but High Salary Growth
- **Risk:** USA has higher visa risk, Germany has language + blocked account requirement

*Full findings will be updated after Phase 2 with 50 universities.*

---
## 🎯 How This Project Covers My Learning Journey
After BTech, I focused on building industry-grade end-to-end projects:
Data Collection -> Cleaning -> SQL Modeling -> Statistics -> ML -> Dashboards -> Business Storytelling.
This project demonstrates skills for Data Analyst / Business Analyst / MIS Analyst roles.

---
## 📚 Documentation & Interview Preparation
Every step has: Work + Documentation + Interview Q&A in `06-Report-and-Documentation/`
- `Step-01-README-Redesign.md` - This step
- `Step-02-Dataset-Expansion.md` - Coming Next
- `Interview-QA-Master.md` - 40 Q&A for Interviews

---
## 🚀 How to Run This Project
1. Clone repo
2. Run `01-Data-Collection/fetch_live_data.py` in Colab
3. Import CSVs to MySQL using scripts in `02-MySQL-Database/`
4. Run ML notebooks in `03-Python-Analysis-ML/`
5. Open Power BI / Tableau dashboards

---
## 👤 Author
**Seeram Ruth Praisy** | BTech Graduate | Aspiring Data Analyst | Visakhapatnam, Andhra Pradesh
Focused on Data Analytics, SQL, Python, Power BI, Tableau, Statistics & ML.
