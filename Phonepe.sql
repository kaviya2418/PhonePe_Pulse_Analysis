--Scenario 1 — Decoding Transaction Dynamics on PhonePe

--1.State-wise Transaction Count Growth (YoY)
SELECT year, SUM(count) AS total_txn_count
FROM agg_transaction
WHERE state = 'karnataka'  -- change state as needed
GROUP BY year
ORDER BY year;
--2.State-wise Transaction Amount Growth (YoY)
SELECT year, SUM(amount) AS total_txn_amount
FROM agg_transaction
WHERE state = 'karnataka'
GROUP BY year
ORDER BY year;
--3.Category-wise Count (Selected State & Year)
SELECT category, SUM(count) AS total_txn_count
FROM agg_transaction
WHERE state = 'karnataka' AND year = 2021
GROUP BY category
ORDER BY total_txn_count DESC;
--4.Category-wise Amount Share (Pie)
SELECT category, SUM(amount) AS total_txn_amount
FROM agg_transaction
WHERE state = 'karnataka' AND year = 2021
GROUP BY category
ORDER BY total_txn_amount DESC;
--5.Top 5 States by Transaction Amount (Selected Year)
SELECT TOP 5 state, SUM(amount) AS total_txn_amount
FROM agg_transaction
WHERE year = 2021
GROUP BY state
ORDER BY total_txn_amount DESC;

--Scenario 2 — Device Dominance & User Engagement

--1.Registered User Growth (YoY)
SELECT year, SUM(registeredUsers) AS total_users
FROM agg_user
WHERE state = 'karnataka'
GROUP BY year
ORDER BY year;
--2.App Opens Growth (YoY)
SELECT year, SUM(appOpens) AS total_app_opens
FROM agg_user
WHERE state = 'karnataka'
GROUP BY year
ORDER BY year;
--3.Users Per Device Brand (Selected State & Year)
SELECT brand, SUM(registeredUsers) AS users
FROM agg_user
WHERE state = 'karnataka' AND year = 2021
GROUP BY brand
ORDER BY users DESC;
--4.Device Brand Market Share (Pie)
SELECT brand, SUM(registeredUsers) AS users
FROM agg_user
WHERE state = 'karnataka' AND year = 2021
GROUP BY brand
ORDER BY users DESC;
--5.Top Engaging States (App Opens)
SELECT TOP 5 state, SUM(appOpens) AS total_app_opens
FROM agg_user
WHERE year = 2021
GROUP BY state
ORDER BY total_app_opens DESC;

--Scenario 3 — Insurance Penetration & Growth Potential

--1.Insurance Count Growth
SELECT year, SUM(count) AS total_insurance_count
FROM agg_insurance
WHERE state = 'karnataka'
GROUP BY year
ORDER BY year;
--2.Insurance Amount Growth
SELECT year, SUM(amount) AS total_insurance_amount
FROM agg_insurance
WHERE state = 'karnataka'
GROUP BY year
ORDER BY year;
--3.Top States by Insurance Amount
SELECT TOP 10 state, SUM(amount) AS total_insurance_amount
FROM agg_insurance
WHERE year = 2021
GROUP BY state
ORDER BY total_insurance_amount DESC;
--4.Top 5 State Insurance Share (Pie)
SELECT TOP 5 state, SUM(amount) AS total_insurance_amount
FROM agg_insurance
WHERE year = 2021
GROUP BY state
ORDER BY total_insurance_amount DESC;
--5.Top 10 Districts Insurance Demand
SELECT TOP 10 district, SUM(amount) AS total_insurance_amount
FROM map_insurance
WHERE year = 2021
GROUP BY district
ORDER BY total_insurance_amount DESC;

--Scenario 4 — Transaction Analysis for Market Expansion

--1.Top 10 Districts by Transaction Amount
SELECT TOP 10 district, SUM(amount) AS total_txn_amount
FROM map_transaction
WHERE year = 2021
GROUP BY district
ORDER BY total_txn_amount DESC;
--2.Top 10 States by Transaction Amount
SELECT TOP 10 state, SUM(amount) AS total_txn_amount
FROM map_transaction
WHERE year = 2021
GROUP BY state
ORDER BY total_txn_amount DESC;
--3.Transaction Growth Trend (Selected State)
SELECT year, SUM(amount) AS total_txn_amount
FROM agg_transaction
WHERE state = 'karnataka'
GROUP BY year
ORDER BY year;
--4.Category-wise Transaction Amount
SELECT category, SUM(amount) AS total_txn_amount
FROM agg_transaction
WHERE state = 'karnataka' AND year = 2021
GROUP BY category
ORDER BY total_txn_amount DESC;
--5.Quarter-wise Transaction Amount
SELECT quarter, SUM(amount) AS total_txn_amount
FROM agg_transaction
WHERE state = 'karnataka' AND year = 2021
GROUP BY quarter
ORDER BY quarter;

--Scenario 5 — User Engagement & Growth Strategy

--1.Top 10 States by Registered Users
SELECT TOP 10 state, SUM(registeredUsers) AS total_users
FROM agg_user
WHERE year = 2021
GROUP BY state
ORDER BY total_users DESC;
--2.Top 10 States by App Opens
SELECT TOP 10 state, SUM(appOpens) AS total_app_opens
FROM agg_user
WHERE year = 2021
GROUP BY state
ORDER BY total_app_opens DESC;
--3.Engagement Growth Trend
SELECT year, SUM(registeredUsers) AS users, SUM(appOpens) AS opens
FROM agg_user
WHERE state = 'karnataka'
GROUP BY year
ORDER BY year;
--4.Top 10 Districts by Registered Users
SELECT TOP 10 place_name AS district, SUM(registeredUsers) AS users
FROM top_user
WHERE category='district' AND year=2021
GROUP BY place_name
ORDER BY users DESC;
--5.Top 10 Pincodes by Registered Users
SELECT TOP 10 place_name AS pincode, SUM(registeredUsers) AS users
FROM top_user
WHERE category='pincode' AND year=2021
GROUP BY place_name
ORDER BY users DESC;

