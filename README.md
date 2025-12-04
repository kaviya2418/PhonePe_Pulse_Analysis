📱 PhonePe Pulse Data Analysis & Interactive Dashboard

A complete end-to-end Data Engineering + Data Analysis + Dashboard project built using the PhonePe Pulse dataset, covering:

✔ JSON → SQL ETL Pipeline
✔ SQL-based analytical insights
✔ 5 Business Case Studies
✔ Interactive Streamlit Dashboard
✔ India Map Visualizations (Plotly)

📌 Project Overview

This project extracts and analyzes the PhonePe Pulse data to uncover digital payment insights across India. The analysis covers:

Transaction trends (YoY, QoQ)

Device brand influence on user engagement

Insurance penetration across states & districts

Market expansion opportunities

Hyperlocal engagement analysis (state → district → pincode)

The final output includes a Streamlit dashboard, SQL analysis, and a business insights report.

🚀 Features
📊 1. Five Business Case Studies

Transaction Dynamics – growth, category split, top states

Device Dominance – registered users, app opens, device brands

Insurance Penetration – state & district level insights

Market Expansion Analysis – top performing districts & states

User Engagement Strategy – registrations, engagement, patterns

📈 2. Interactive Dashboard (Streamlit)

State & year filters

Dynamic charts (line, bar, pie, scatter)

India map visualization (Choropleth)

Fully automated SQL connection

Run dashboard:

streamlit run phonepe_dashboard.py

🗄️ 3. SQL Database Structure (9 Tables)
Category	Tables
Aggregated	agg_transaction, agg_user, agg_insurance
Map	map_transaction, map_user, map_insurance
Top	top_transaction, top_user, top_insurance

Database created in SQL Server using pyodbc.

🔧 Tech Stack
Languages

Python

SQL

Libraries

pandas

matplotlib

seaborn

plotly

pyodbc

streamlit

Tools

SQL Server

Jupyter Notebook

GitHub

📂 Project Structure
PhonePe_Pulse_Analysis/
│── phonepe_dashboard.py        # Streamlit application
│── phonepe.ipynb               # JSON → SQL ETL pipeline
│── phonepe.sql                 # All SQL queries
│── PhonePe_Documentation.docx  # Final report
│── PhonePe_Presentation.pptx   # Final presentation slides
│── requirements.txt            # Python dependencies
│── screenshots/                # Dashboard images
│── README.md                   # Project description

🔄 ETL Pipeline (JSON → SQL → Dashboard)

Extract
Clone PhonePe Pulse official repository

git.Repo.clone_from("https://github.com/PhonePe/pulse.git", "D:/PhonePe_Project/data")


Transform

Parse JSON

Normalize nested data

Clean inconsistent state names

Format amounts and counts

Load
Insert into 9 SQL tables using pyodbc.

Analyze + Visualize
Use SQL + Streamlit to build interactive stories.

📘 Business Insights Summary
🔹 Transaction Growth

Strong YoY growth in digital payment adoption.

Recharge, P2P Transfer dominate usage.

🔹 Device Engagement

Xiaomi, Samsung, Vivo lead user base.

App opens correlate strongly with registered users.

🔹 Insurance Penetration

High in metro districts.

Large untapped rural potential.

🔹 Market Expansion

Bengaluru Urban, Mumbai, Hyderabad are top-performing districts.

Several Tier-2 regions show rising adoption → opportunity zones.

🔹 User Growth

Maharashtra, Karnataka dominate registrations.

High engagement in southern & western states.

🧠 Recommendations

Increase marketing focus in emerging districts

Promote underused transaction categories

Launch micro-insurance plans for rural regions

Optimize app performance for top device brands

Strengthen merchant onboarding in high-growth regions

▶️ How to Run the Dashboard
1. Install dependencies
pip install -r requirements.txt

2. Run Streamlit App
streamlit run phonepe_dashboard.py

3. Ensure SQL Server is running

Database name: Phonepe

Local server: KAVIYA\SQLEXPRESS (change if needed)
