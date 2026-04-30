import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
import streamlit as st
import seaborn as sns

st.header("EDA (Exploratory Data Analysis) of Indian Premier League 2024")

data1 = pd.read_csv("matches.csv") 
orange = pd.read_csv("orange_cap.csv") 
purple = pd.read_csv("purple_cap.csv")

#=================================ROW data of IPL=========

st.header("ROW data of IPL ")
st.write(data1)
numeric_cols = data1.select_dtypes(include='number').columns.tolist()
fig0,ax0=plt.subplots()
option1 = st.selectbox("Select column to plot:", numeric_cols, key="box1")
sns.barplot(x="venue",y=option1,data=data1,ax=ax0,palette="rainbow")
plt.xticks(rotation=90)         
st.pyplot(fig0)

#=======================heatmap---relationship of database================
st.header("Relationship of database")
fig01, ax01 = plt.subplots()

sns.heatmap(
    data1.corr(numeric_only=True), 
    annot=True,
    cmap="coolwarm",
    ax=ax01
)

st.pyplot(fig01)

col1, col2 = st.columns(2)

# ================= ORANGE CAP =================
with col1:
    st.header("Top Run Scorers in IPL 2025 ")
    st.write("🔥 Orange Cap Player")
    st.write(orange)

    orange_cols = orange.select_dtypes(include='number').columns.tolist()
    orange_cap = st.selectbox("Select column:", orange_cols, key="box2")

    fig1, ax1 = plt.subplots()

    sns.barplot(
        x="Batsman",
        y=orange_cap,
        data=orange,
        ax=ax1,
        palette="Blues"  
    )

    plt.xticks(rotation=90)

    st.pyplot(fig1)

# ================= PURPLE CAP =================
with col2:
    st.header("Top Wicket Takers in IPL 2025")
    st.write("🟣 Purple Cap Player")
    st.write(purple)

    purple_cols = purple.select_dtypes(include='number').columns.tolist()
    purple_cap = st.selectbox("Select column:", purple_cols, key="box3")

    fig2, ax2 = plt.subplots()

    sns.barplot(
        x="Bowler",
        y=purple_cap,
        data=purple,
        ax=ax2,
        palette="rainbow" 
    )

    plt.xticks(rotation=90)

    st.pyplot(fig2)
#============================== Highest Run Chase ==================
st.header("Highest Run Chase")
st.subheader("The highest successful run chase in IPL 2025 runs.")
data1["wb_wickets"] = pd.to_numeric(data1["wb_wickets"], errors="coerce")

wickets = data1[(data1["wb_wickets"] >= 1) & (data1["wb_wickets"] <= 10)]

wickets = wickets.sort_values(by="second_ings_score", ascending=False)

fig, ax = plt.subplots()

sns.barplot(
    x="second_ings_score",
    y="match_winner",
    data=wickets,
    ax=ax,
    palette="viridis"
)
plt.xticks(rotation=90)

st.pyplot(fig)
st.write(wickets.head(5))

#==================Champion Team in ipl 2025=========
st.header("Champion Team in IPL 2025")
Champion = data1[data1["match_id"] == 74 ]
st.write(Champion)
st.write("This is Abhinandan Rai 😄")