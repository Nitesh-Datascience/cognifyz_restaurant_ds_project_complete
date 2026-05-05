import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Restaurant Data Science Dashboard", layout="wide")
st.title("Restaurant Data Science Dashboard")
st.write("Cognifyz Data Science Internship Project: exploration, visualization, and insights.")

@st.cache_data
def load_data():
    df = pd.read_csv("data/processed_restaurant_dataset.csv")
    return df

df = load_data()

st.sidebar.header("Filters")
city = st.sidebar.multiselect("Select City", sorted(df['City'].unique()), default=[])
price = st.sidebar.multiselect("Select Price Range", sorted(df['Price range'].unique()), default=[])
filtered = df.copy()
if city:
    filtered = filtered[filtered['City'].isin(city)]
if price:
    filtered = filtered[filtered['Price range'].isin(price)]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Restaurants", f"{len(filtered):,}")
c2.metric("Average Rating", f"{filtered['Aggregate rating'].mean():.2f}")
c3.metric("Online Delivery %", f"{filtered['Has Online delivery'].eq('Yes').mean()*100:.1f}%")
c4.metric("Table Booking %", f"{filtered['Has Table booking'].eq('Yes').mean()*100:.1f}%")

st.subheader("Top Cities and Cuisines")
left, right = st.columns(2)
with left:
    st.bar_chart(filtered['City'].value_counts().head(10))
with right:
    st.bar_chart(filtered['Primary Cuisine'].value_counts().head(10))

st.subheader("Rating Distribution")
fig, ax = plt.subplots()
ax.hist(filtered['Aggregate rating'], bins=20)
ax.set_xlabel("Aggregate rating")
ax.set_ylabel("Restaurants")
st.pyplot(fig)

st.subheader("Average Rating by Price Range")
st.bar_chart(filtered.groupby('Price range')['Aggregate rating'].mean())

st.subheader("Map View")
st.map(filtered.rename(columns={'Latitude':'lat','Longitude':'lon'})[['lat','lon']].dropna())

st.subheader("Data Preview")
st.dataframe(filtered.head(100))
