import streamlit as st
import pyodbc
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

st.set_page_config(page_title="PhonePe Pulse Dashboard", layout="wide")

# ---------- DATABASE CONNECTION ----------
def get_conn():
    return pyodbc.connect(
        "Driver={SQL Server};"
        "Server=KAVIYA\\SQLEXPRESS;"
        "Database=Phonepe;"
        "Trusted_Connection=yes;"
    )

# ---------- SIDEBAR NAVIGATION ----------
st.sidebar.title("📊 Navigation")
page = st.sidebar.radio("Go to", ["Home", "Analysis"])

# =========================================================
# 🏠 HOME PAGE
# =========================================================
if page == "Home":
    st.title("📱 PhonePe Pulse – Interactive Analytics Dashboard")
    st.write("Visualizing India’s Digital Payment Evolution")

    conn = get_conn()

    query_map = """
    SELECT state, SUM(amount) AS total_transaction_amount
    FROM agg_transaction
    GROUP BY state
    """
    df_map = pd.read_sql(query_map, conn)
    df_map["state"] = df_map["state"].str.lower()

    # Fix state name mismatch for proper Map display
    state_name_mapping = {
        "andaman-&-nicobar-islands": "Andaman & Nicobar",
        "andhra-pradesh": "Andhra Pradesh",
        "arunachal-pradesh": "Arunachal Pradesh",
        "assam": "Assam",
        "bihar": "Bihar",
        "chandigarh": "Chandigarh",
        "chhattisgarh": "Chhattisgarh",
        "dadra-&-nagar-haveli-&-daman-&-diu": "Dadra & Nagar Haveli and Daman & Diu",
        "delhi": "Delhi",
        "goa": "Goa",
        "gujarat": "Gujarat",
        "haryana": "Haryana",
        "himachal-pradesh": "Himachal Pradesh",
        "jammu-&-kashmir": "Jammu & Kashmir",
        "jharkhand": "Jharkhand",
        "karnataka": "Karnataka",
        "kerala": "Kerala",
        "ladakh": "Ladakh",
        "madhya-pradesh": "Madhya Pradesh",
        "maharashtra": "Maharashtra",
        "manipur": "Manipur",
        "meghalaya": "Meghalaya",
        "mizoram": "Mizoram",
        "nagaland": "Nagaland",
        "odisha": "Odisha",
        "puducherry": "Puducherry",
        "punjab": "Punjab",
        "rajasthan": "Rajasthan",
        "sikkim": "Sikkim",
        "tamil-nadu": "Tamil Nadu",
        "telangana": "Telangana",
        "tripura": "Tripura",
        "uttar-pradesh": "Uttar Pradesh",
        "uttarakhand": "Uttarakhand",
        "west-bengal": "West Bengal",
    }
    df_map["state"] = df_map["state"].replace(state_name_mapping)

    geojson_url = (
        "https://gist.githubusercontent.com/jbrobst/"
        "56c13bbbf9d97d187fea01ca62ea5112/raw/"
        "e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson"
    )

    st.subheader("🗺️ India State-wise Transaction Amount")
    fig = px.choropleth(
        df_map,
        geojson=geojson_url,
        featureidkey="properties.ST_NM",
        locations="state",
        color="total_transaction_amount",
        color_continuous_scale="Blues",
    )
    fig.update_geos(fitbounds="locations", visible=False)
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# 📊 ANALYSIS PAGE
# =========================================================
else:
    st.title("📈 Business Case Study Analysis")

    case = st.selectbox(
        "Choose a Case Study",
        [
            "1. Decoding Transaction Dynamics on PhonePe",
            "2. Device Dominance and User Engagement",
            "3. Insurance Penetration and Growth Potential",
            "4. Transaction Analysis for Market Expansion",
            "5. User Engagement and Growth Strategy",
        ],
    )

    conn = get_conn()

    # =====================================================
    # SCENARIO 1 – Decoding Transaction Dynamics
    # =====================================================
    if case.startswith("1."):
        st.header("📊 Scenario 1: Decoding Transaction Dynamics")

        states_df = pd.read_sql(
            "SELECT DISTINCT state FROM agg_transaction ORDER BY state", conn
        )
        state_sel = st.selectbox("Select State", states_df["state"])

        years_df = pd.read_sql(
            "SELECT DISTINCT year FROM agg_transaction ORDER BY year", conn
        )
        year_sel = st.selectbox("Select Year", years_df["year"])

        col1, col2 = st.columns(2)

        # 1) Count trend
        with col1:
            st.subheader("📈 Transaction Count Growth (YoY)")
            q1 = f"""
            SELECT year, SUM(count) AS count
            FROM agg_transaction
            WHERE state='{state_sel}'
            GROUP BY year ORDER BY year;
            """
            df1 = pd.read_sql(q1, conn)
            fig, ax = plt.subplots()
            sns.lineplot(df1, x="year", y="count", marker="o", ax=ax)
            ax.set_ylabel("Transaction Count")
            st.pyplot(fig)

        # 2) Amount trend
        with col2:
            st.subheader("💰 Transaction Amount Growth (YoY)")
            q2 = f"""
            SELECT year, SUM(amount) AS amount
            FROM agg_transaction
            WHERE state='{state_sel}'
            GROUP BY year ORDER BY year;
            """
            df2 = pd.read_sql(q2, conn)
            fig, ax = plt.subplots()
            sns.lineplot(df2, x="year", y="amount", marker="o", color="green", ax=ax)
            ax.set_ylabel("Transaction Amount")
            st.pyplot(fig)

        col3, col4 = st.columns(2)

        # 3) Category-wise count
        with col3:
            st.subheader("🏷 Category-wise Count")
            q3 = f"""
            SELECT category, SUM(count) AS count
            FROM agg_transaction
            WHERE state='{state_sel}' AND year={year_sel}
            GROUP BY category ORDER BY count DESC;
            """
            df3 = pd.read_sql(q3, conn)
            fig, ax = plt.subplots()
            sns.barplot(df3, x="category", y="count", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # 4) Category share pie
        with col4:
            fig, ax = plt.subplots()
            ax.pie(df3["count"], labels=df3["category"], autopct="%1.1f%%")
            ax.set_title("Category Market Share (Count)")
            st.pyplot(fig)

        # 5) Top states
        st.subheader("🏆 Top 5 States by Transaction Amount")
        q4 = f"""
        SELECT TOP 5 state, SUM(amount) AS amount
        FROM agg_transaction
        WHERE year={year_sel}
        GROUP BY state
        ORDER BY amount DESC;
        """
        df4 = pd.read_sql(q4, conn)
        fig, ax = plt.subplots()
        sns.barplot(df4, x="state", y="amount", ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

    # =====================================================
    # SCENARIO 2 – Device Dominance & User Engagement
    # =====================================================
    elif case.startswith("2."):
        st.header("📱 Scenario 2: Device Dominance & User Engagement")

        states_df = pd.read_sql(
            "SELECT DISTINCT state FROM agg_user ORDER BY state", conn
        )
        state_sel = st.selectbox("Select a State", states_df["state"])

        years_df = pd.read_sql(
            "SELECT DISTINCT year FROM agg_user ORDER BY year", conn
        )
        year_sel = st.selectbox("Select a Year", years_df["year"])

        col1, col2 = st.columns(2)

        # 1) Registered users trend
        with col1:
            st.subheader("📈 Registered Users Growth")
            q1 = f"""
            SELECT year, SUM(registeredUsers) AS users
            FROM agg_user
            WHERE state='{state_sel}'
            GROUP BY year ORDER BY year;
            """
            df1 = pd.read_sql(q1, conn)
            fig, ax = plt.subplots()
            sns.lineplot(df1, x="year", y="users", marker="o", ax=ax)
            ax.set_ylabel("Users")
            st.pyplot(fig)

        # 2) App opens trend
        with col2:
            st.subheader("📲 App Opens Growth")
            q2 = f"""
            SELECT year, SUM(appOpens) AS opens
            FROM agg_user
            WHERE state='{state_sel}'
            GROUP BY year ORDER BY year;
            """
            df2 = pd.read_sql(q2, conn)
            fig, ax = plt.subplots()
            sns.lineplot(df2, x="year", y="opens", marker="o", color="green", ax=ax)
            ax.set_ylabel("App Opens")
            st.pyplot(fig)

        col3, col4 = st.columns(2)

        # 3) Users per device brand
        with col3:
            st.subheader("📌 Users Per Device Brand")
            q3 = f"""
            SELECT brand, SUM(registeredUsers) AS users
            FROM agg_user
            WHERE state='{state_sel}' AND year={year_sel}
            GROUP BY brand ORDER BY users DESC;
            """
            df3 = pd.read_sql(q3, conn)
            fig, ax = plt.subplots()
            sns.barplot(df3, x="brand", y="users", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # 4) Brand share pie
        with col4:
            fig, ax = plt.subplots()
            ax.pie(df3["users"], labels=df3["brand"], autopct="%1.1f%%")
            ax.set_title("Device Brand Market Share")
            st.pyplot(fig)

        # 5) Top engaging states
        st.subheader("🏆 Top 5 Engaging States")
        q4 = f"""
        SELECT TOP 5 state, SUM(appOpens) AS opens
        FROM agg_user
        WHERE year={year_sel}
        GROUP BY state
        ORDER BY opens DESC;
        """
        df4 = pd.read_sql(q4, conn)
        fig, ax = plt.subplots()
        sns.barplot(df4, x="state", y="opens", ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

    # =====================================================
    # SCENARIO 3 – Insurance Penetration & Growth
    # =====================================================
    elif case.startswith("3."):
        st.header("🛡️ Scenario 3: Insurance Penetration & Growth Potential")

        states_df = pd.read_sql(
            "SELECT DISTINCT state FROM agg_insurance ORDER BY state", conn
        )
        state_sel = st.selectbox("Select a State", states_df["state"])

        years_df = pd.read_sql(
            "SELECT DISTINCT year FROM agg_insurance ORDER BY year", conn
        )
        year_sel = st.selectbox("Select a Year", years_df["year"])

        col1, col2 = st.columns(2)

        # 1) Insurance count trend
        with col1:
            st.subheader("📈 Insurance Count Growth")
            q1 = f"""
            SELECT year, SUM(count) AS ins_count
            FROM agg_insurance
            WHERE state='{state_sel}'
            GROUP BY year ORDER BY year;
            """
            df1 = pd.read_sql(q1, conn)
            fig, ax = plt.subplots()
            sns.lineplot(df1, x="year", y="ins_count", marker="o", ax=ax)
            ax.set_ylabel("Insurance Count")
            st.pyplot(fig)

        # 2) Insurance amount trend
        with col2:
            st.subheader("💰 Insurance Amount Growth")
            q2 = f"""
            SELECT year, SUM(amount) AS ins_amount
            FROM agg_insurance
            WHERE state='{state_sel}'
            GROUPBY year ORDER BY year;
            """
            # small typo fix:
            q2 = q2.replace("GROUPBY", "GROUP BY")
            df2 = pd.read_sql(q2, conn)
            fig, ax = plt.subplots()
            sns.lineplot(df2, x="year", y="ins_amount", marker="o", color="green", ax=ax)
            ax.set_ylabel("Insurance Amount")
            st.pyplot(fig)

        col3, col4 = st.columns(2)

        # 3) Top 10 states by insurance amount
        with col3:
            st.subheader("Top 10 States by Insurance Amount")
            q3 = f"""
            SELECT state, SUM(amount) AS ins_amt
            FROM agg_insurance
            WHERE year={year_sel}
            GROUP BY state
            ORDER BY ins_amt DESC;
            """
            df3 = pd.read_sql(q3, conn)
            fig, ax = plt.subplots()
            sns.barplot(df3.head(10), x="state", y="ins_amt", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # 4) Top 5 state share pie
        with col4:
            fig, ax = plt.subplots()
            ax.pie(df3.head(5)["ins_amt"], labels=df3.head(5)["state"], autopct="%1.1f%%")
            ax.set_title("Top 5 States – Insurance Share")
            st.pyplot(fig)

        # 5) Top 10 districts by insurance demand
        st.subheader("Top 10 Districts by Insurance Demand")
        q4 = f"""
        SELECT TOP 10 district, SUM(amount) AS ins_amt
        FROM map_insurance
        WHERE year={year_sel}
        GROUP BY district
        ORDER BY ins_amt DESC;
        """
        df4 = pd.read_sql(q4, conn)
        fig, ax = plt.subplots()
        sns.barplot(df4, x="district", y="ins_amt", ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

    # =====================================================
    # SCENARIO 4 – Transaction Analysis for Market Expansion
    # =====================================================
    elif case.startswith("4."):
        st.header("🌍 Scenario 4: Transaction Analysis for Market Expansion")

        # Use years from agg_transaction (reliable)
        years_df = pd.read_sql(
            "SELECT DISTINCT year FROM agg_transaction ORDER BY year", conn
        )
        year_sel = st.selectbox("Select Year", years_df["year"])

        col1, col2 = st.columns(2)

        # 1) Top districts by txn amount (map_transaction)
        with col1:
            st.subheader("🏆 Top 10 Districts by Transaction Amount")
            q1 = f"""
            SELECT TOP 10 district, SUM(amount) AS txn_amt
            FROM map_transaction
            WHERE year={year_sel}
            GROUP BY district
            ORDER BY txn_amt DESC;
            """
            df1 = pd.read_sql(q1, conn)
            fig, ax = plt.subplots()
            sns.barplot(df1, x="district", y="txn_amt", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # 2) Top states by txn amount (map_transaction)
        with col2:
            st.subheader("📌 Top 10 States by Transaction Amount")
            q2 = f"""
            SELECT TOP 10 state, SUM(amount) AS txn_amt
            FROM map_transaction
            WHERE year={year_sel}
            GROUP BY state
            ORDER BY txn_amt DESC;
            """
            df2 = pd.read_sql(q2, conn)
            fig, ax = plt.subplots()
            sns.barplot(df2, x="state", y="txn_amt", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        st.subheader("📈 Transaction Growth Trend – Selected State")

        # IMPORTANT FIX: get states from agg_transaction, not map_transaction
        states_df = pd.read_sql(
            "SELECT DISTINCT state FROM agg_transaction ORDER BY state", conn
        )
        state_sel = st.selectbox("Select State", states_df["state"])

        # 3) Growth trend for chosen state
        q3 = f"""
        SELECT year, SUM(amount) AS txn_amt
        FROM agg_transaction
        WHERE state='{state_sel}'
        GROUP BY year
        ORDER BY year;
        """
        df3 = pd.read_sql(q3, conn)
        fig, ax = plt.subplots()
        sns.lineplot(df3, x="year", y="txn_amt", marker="o", color="green", ax=ax)
        ax.set_ylabel("Transaction Amount")
        st.pyplot(fig)

        col3, col4 = st.columns(2)

        # 4) Category-wise transaction amount
        with col3:
            st.subheader("💳 Category-wise Transaction Amount")
            q4 = f"""
            SELECT category, SUM(amount) AS txn_amt
            FROM agg_transaction
            WHERE state='{state_sel}' AND year={year_sel}
            GROUP BY category
            ORDER BY txn_amt DESC;
            """
            df4 = pd.read_sql(q4, conn)
            fig, ax = plt.subplots()
            sns.barplot(df4, x="category", y="txn_amt", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # 5) Quarter-wise transaction amount
        with col4:
            st.subheader("⏱ Quarter-wise Transaction Amount")
            q5 = f"""
            SELECT quarter, SUM(amount) AS txn_amt
            FROM agg_transaction
            WHERE state='{state_sel}' AND year={year_sel}
            GROUP BY quarter
            ORDER BY quarter;
            """
            df5 = pd.read_sql(q5, conn)
            fig, ax = plt.subplots()
            sns.barplot(df5, x="quarter", y="txn_amt", ax=ax)
            st.pyplot(fig)

    # =====================================================
    # SCENARIO 5 – User Engagement & Growth Strategy
    # =====================================================
    elif case.startswith("5."):
        st.header("📲 Scenario 5: User Engagement & Growth Strategy")

        years_df = pd.read_sql(
            "SELECT DISTINCT year FROM agg_user ORDER BY year", conn
        )
        year_sel = st.selectbox("Select Year", years_df["year"])

        col1, col2 = st.columns(2)

        # 1) Top states by registered users
        with col1:
            st.subheader("🏆 Top 10 States by Registered Users")
            q1 = f"""
            SELECT TOP 10 state, SUM(registeredUsers) AS users
            FROM agg_user
            WHERE year={year_sel}
            GROUP BY state
            ORDER BY users DESC;
            """
            df1 = pd.read_sql(q1, conn)
            fig, ax = plt.subplots()
            sns.barplot(df1, x="state", y="users", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # 2) Top states by app opens
        with col2:
            st.subheader("🔥 Top 10 States by App Opens")
            q2 = f"""
            SELECT TOP 10 state, SUM(appOpens) AS opens
            FROM agg_user
            WHERE year={year_sel}
            GROUP BY state
            ORDER BY opens DESC;
            """
            df2 = pd.read_sql(q2, conn)
            fig, ax = plt.subplots()
            sns.barplot(df2, x="state", y="opens", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # 3) Engagement growth trend – chosen state
        st.subheader("📈 Engagement Growth Trend – Selected State")
        states_df = pd.read_sql(
            "SELECT DISTINCT state FROM agg_user ORDER BY state", conn
        )
        state_sel = st.selectbox("Select State for Trend", states_df["state"])

        q3 = f"""
        SELECT year,
               SUM(registeredUsers) AS users,
               SUM(appOpens) AS opens
        FROM agg_user
        WHERE state='{state_sel}'
        GROUP BY year
        ORDER BY year;
        """
        df3 = pd.read_sql(q3, conn)
        fig = px.line(df3, x="year", y=["users", "opens"], markers=True)
        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="Count",
            legend_title="Metric",
            title=f"Users vs App Opens – {state_sel}",
        )
        st.plotly_chart(fig, use_container_width=True)

        col3, col4 = st.columns(2)

        # 4) Top districts by registered users (from top_user)
        with col3:
            st.subheader("📌 Top 10 Districts by Registered Users")
            q4 = f"""
            SELECT TOP 10 place_name AS district, SUM(registeredUsers) AS users
            FROM top_user
            WHERE category='district'
              AND year={year_sel}
            GROUP BY place_name
            ORDER BY users DESC;
            """
            df4 = pd.read_sql(q4, conn)
            fig, ax = plt.subplots()
            sns.barplot(df4, x="district", y="users", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # 5) Top pincodes by registered users
        with col4:
            st.subheader("📌 Top 10 Pincodes by Registered Users")
            q5 = f"""
            SELECT TOP 10 place_name AS pincode, SUM(registeredUsers) AS users
            FROM top_user
            WHERE category='pincode'
              AND year={year_sel}
            GROUP BY place_name
            ORDER BY users DESC;
            """
            df5 = pd.read_sql(q5, conn)
            fig, ax = plt.subplots()
            sns.barplot(df5, x="pincode", y="users", ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)
