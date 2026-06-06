import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.title("Global Happiness Insights Dashboard (2023)")
st.write("This dashboard provides an interactive analysis of the World Happiness Report 2023 dataset.")
df = pd.read_csv("WHR2023.csv")
original_shape = df.shape
missing_before = df.isnull().sum().sum()
duplicates_before = df.duplicated().sum()
df["Country name"] = df["Country name"].str.strip()
df = df.dropna()
df = df.drop_duplicates()
st.header("Dataset Overview")
st.write("Number of Rows:", df.shape[0])
st.write("Number of Columns:", df.shape[1])
st.write("Column Names:")
st.write(df.columns.tolist())
st.write("Dataset Preview:")
st.write(df.head())
st.header("Statistical Summary")
st.write(df.describe())
st.header("Data Cleaning Summary")
col1, col2, col3 = st.columns(3)
with col1:
    st.write("Missing Values Found")
    st.write(missing_before)
with col2:
    st.write("Duplicate Rows Found")
    st.write(duplicates_before)
with col3:
    st.write("Final Dataset Shape")
    st.write(df.shape)
st.header("Key Performance Indicators (KPIs)")
total_countries = df["Country name"].nunique()
average_happiness = round(df["Ladder score"].mean(),2)
happiest_country = df.loc[df["Ladder score"].idxmax(),"Country name"]
least_happy_country = df.loc[df["Ladder score"].idxmin(),"Country name"]
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.write("Total Countries")
    st.write(total_countries)
with col2:
    st.write("Average Happiness Score")
    st.write(average_happiness)
with col3:
    st.write("Happiest Country")
    st.write(happiest_country)
with col4:
    st.write("Least Happy Country")
    st.write(least_happy_country)
st.header("Dashboard Filters")
metric = st.selectbox(
    "Select Metric",["Ladder score","Logged GDP per capita","Social support","Healthy life expectancy","Freedom to make life choices","Generosity","Perceptions of corruption"])
top_n = st.slider("Select Number of Countries",5,20,10)
st.header("Country Ranking Analysis")
top_df = df.nlargest(top_n, metric)
bottom_df = df.nsmallest(top_n, metric)
col1, col2 = st.columns(2)
with col1:
  fig = px.bar(top_df,x="Country name",y=metric,title=f"Top {top_n} Countries by {metric}")
  st.plotly_chart(fig)
with col2:
    fig = px.bar(bottom_df,x="Country name",y=metric,title=f"Bottom {top_n} Countries by {metric}")
    st.plotly_chart(fig)
st.header("Relationship Analysis")
fig = px.scatter(df,x="Logged GDP per capita",y="Ladder score",hover_name="Country name",title="GDP vs Happiness")
st.plotly_chart(fig)

fig = px.scatter(df,x="Freedom to make life choices",y="Ladder score",hover_name="Country name",title="Freedom vs Happiness")
st.plotly_chart(fig)

fig = px.scatter(df,x="Generosity",y="Ladder score",hover_name="Country name",title="Generosity vs Happiness")
st.plotly_chart(fig)

fig= px.scatter(df,x="Perceptions of corruption",y="Ladder score",hover_name="Country name",title="Corruption vs Happiness")
st.plotly_chart(fig)

st.header("Correlation Analysis")
numeric_columns = df.select_dtypes(include=np.number)
correlation = numeric_columns.corr()
fig = px.imshow(correlation,text_auto=True,title="Correlation Matrix"
)
st.plotly_chart(fig)
st.header("Key Findings")
st.write("1. Countries with higher GDP per capita generally tend to have higher happiness scores.")
st.write("2. Freedom to make life choices positively influences happiness.")
st.write("3. Economic and social indicators contribute significantly to overall well-being.")
st.write("4. Happiness levels vary considerably across different countries.")
