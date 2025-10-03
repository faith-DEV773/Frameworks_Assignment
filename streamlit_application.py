import streamlit as st

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research metadata")

# Slider for year selection
min_year, max_year = int(df_clean['year'].min()), int(df_clean['year'].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))

# Filter data
filtered = df_clean[(df_clean['year'] >= year_range[0]) & (df_clean['year'] <= year_range[1])]

st.write(f"Showing {filtered.shape[0]} papers")

# Show sample
st.dataframe(filtered[['title', 'journal', 'year']].head())

# Add plots
st.bar_chart(filtered['year'].value_counts().sort_index())
