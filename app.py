import streamlit as st

pg = st.navigation([st.Page("music_explorer.py", title="Music Data Explorer"), st.Page("pages/YouTube_Wrapped.py", title="YouTube Wrapped"),])
pg.run()