# Seattle Weather: A Narrative Visualization

A Streamlit data journalism project exploring seasonality, extremes, and daily patterns in Seattle weather. Built with Altair for interactive visualizations.

DATA 22700 — University of Chicago

## Overview

This project tells a visual story about Seattle weather using the `vega_datasets.seattle_weather` dataset (~1,500 days of daily observations: temperature, precipitation, wind, weather type).

The narrative is split across three pages:
- **Story** — author-driven walkthrough of seasonality, extremes, and the precipitation-temperature relationship
- **Explore** — reader-driven interactive charts (filter by weather type, click-to-link views)
- **Methodology** — data sources, limitations, and design decisions

## Stack

- Streamlit (multi-page app)
- Altair (declarative interactive charts)
- Pandas + vega_datasets

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the URL Streamlit prints (usually http://localhost:8501).

## Project Structure

```
app.py              Landing page
pages/
  1_Story.py        Author-driven narrative
  2_Explore.py      Interactive exploration
  3_Methods.py      Data and methodology notes
charts/
  charts.py         Altair chart constructors + shared theme
utils/
  io.py             Dataset loader
images/             Story images
```
