import streamlit as st
import pandas as pd
from scraper import scrape_all

st.set_page_config(page_title="News Scraper Dashboard", page_icon="📰", layout="wide")

st.title("📰 News Headline Scraper & Dashboard")
st.markdown("Aggregate tech news from multiple sources, analyze by category, and export.")

if st.button("🔄 Fetch Latest Headlines"):
    with st.spinner("Scraping Hacker News and TechCrunch..."):
        try:
            df = scrape_all(limit=15)
            st.session_state["news_df"] = df
            st.success(f"Fetched {len(df)} headlines")
        except Exception as e:
            st.error(f"Error: {e}")

if "news_df" in st.session_state:
    df = st.session_state["news_df"]

    col1, col2 = st.columns(2)
    col1.metric("Total Headlines", len(df))
    if "category" in df.columns:
        col2.metric("Categories", df["category"].nunique())

    st.subheader("📋 Headlines")
    st.dataframe(df[["source", "title", "category", "url"]], use_container_width=True, hide_index=True)

    st.subheader("📊 Source Distribution")
    source_counts = df["source"].value_counts().reset_index()
    source_counts.columns = ["Source", "Count"]
    st.bar_chart(source_counts.set_index("Source"))

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Export to CSV",
        data=csv,
        file_name="news_headlines.csv",
        mime="text/csv",
    )
else:
    st.info("👆 Click 'Fetch Latest Headlines' to load data.")
