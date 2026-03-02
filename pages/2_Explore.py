import streamlit as st
from utils.io import load_weather
from charts.charts import chart_dashboard, chart_wind_vs_temp_interactive

st.set_page_config(page_title="Explore", layout="wide")
df = load_weather()

st.title("Interactive Exploratory View")
st.write("Use interaction to validate and extend the story—focus on one weather type, then zoom into a time window.")

st.altair_chart(chart_dashboard(df), use_container_width=True)

st.markdown("**Guided prompts:**")
st.write("- Filter to one weather type (e.g., `sun`, `rain`)—does the temperature distribution shift?")
st.write("- Brush a specific year—do extremes cluster in particular periods?")
st.write("- Compare histogram shape across weather types—what changes most: center, spread, or tails?")

st.header("Wind Speed vs Temperature")
st.write("Click on a weather type in the legend to highlight those points. This lets you see whether certain weather types cluster in specific wind-temperature ranges.")
st.altair_chart(chart_wind_vs_temp_interactive(df), use_container_width=True)
st.caption("Try clicking different weather types to see how wind and temperature relate for each category.")
