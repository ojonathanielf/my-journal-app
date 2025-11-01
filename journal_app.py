import streamlit as st
import pandas as pd
from datetime import datetime

# --- Page Configuration ---
st.set_page_config(page_title="My Colorful Journal", page_icon="📝", layout="centered")

# --- Initialize Storage ---
if 'journal_entries' not in st.session_state:
    st.session_state.journal_entries = []
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = True  # default to dark grey theme

# --- Theme Toggle UI ---
st.markdown(
    "<div style='display:flex; justify-content:center; align-items:center; gap:12px; margin-bottom:10px;'>"
    "<label for='theme_toggle' style='font-weight:600;'>Theme</label>", unsafe_allow_html=True
)
col1, col2 = st.columns([1, 6])
with col1:
    toggle = st.checkbox("Dark (soft)", value=st.session_state.dark_mode, key='theme_checkbox')
    st.session_state.dark_mode = toggle
with col2:
    st.markdown("<div style='text-align:left; color:var(--muted);'>Toggle between dark-grey and light themes. Responsive layout included.</div>", unsafe_allow_html=True)

# --- CSS for both themes + responsive design ---
css = f"""
<style>
:root {{
  --bg: {'#1f2933' if st.session_state.dark_mode else '#f9fafc'};
  --card: {'#263238' if st.session_state.dark_mode else '#ffffff'};
  --text: {'#e6eef6' if st.session_state.dark_mode else '#0f1724'};
  --muted: {'#9aa6b2' if st.session_state.dark_mode else '#475569'};
  --accent: #4CAF50;
  --accent-2: #2E8B57;
  --radius: 14px;
}}
html, body, .main {{ background-color: var(--bg) !important; color: var(--text) !important; }}

/* Container */
.stApp > main {{
  padding: 18px 16px;
}}
.container {{
  max-width: 920px;
  margin: 0 auto;
}}
.header {{
  text-align: center;
  margin-bottom: 14px;
}}
.card {{
  background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(0,0,0,0.03));
  background-color: var(--card) !important;
  color: var(--text) !important;
  border-radius: var(--radius);
  padding: 16px;
  box-shadow: 0 6px 18px rgba(2,6,23,0.25);
  margin-bottom: 12px;
}}
.input, .textarea, .stButton button {{
  border-radius: 12px !important;
}}
.stTextInput > div > div > input, .stTextArea textarea {{
  padding: 12px !important;
  border: 1px solid rgba(0,0,0,0.08) !important;
  background: transparent !important;
  color: var(--text) !important;
}}
.stButton button {{
  background: var(--accent) !important;
  color: #fff !important;
  border-radius: 10px !important;
  padding: 8px 14px !important;
  font-weight: 600;
}}
.stButton button:hover {{ transform: translateY(-2px) }}

.entry-card {{
  border-radius: 12px;
  padding: 12px;
  margin-bottom: 10px;
  background: rgba(0,0,0,0.03);
}}
.entry-title {{
  font-size: 1.05rem;
  color: var(--accent-2);
  margin: 0 0 6px 0;
}}
.entry-content {{
  margin: 6px 0 8px 0;
  white-space: pre-wrap;
}}
.timestamp {{
  color: var(--muted);
  font-size: 0.85rem;
}}

/* Responsive adjustments */
@media (max-width: 640px) {{
  .container {{ padding: 0 12px; }}
  .entry-title {{ font-size: 1rem; }}
  .stTextArea textarea {{ min-height: 160px !important; }}
}}
@media (min-width: 641px) and (max-width: 1024px) {{
  .container {{ max-width: 760px; }}
  .stTextArea textarea {{ min-height: 220px !important; }}
}}
@media (min-width: 1025px) {{
  .container {{ max-width: 920px; }}
  .stTextArea textarea {{ min-height: 260px !important; }}
}}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

# --- Header ---
st.markdown("<div class='container'><div class='header'><h1 style='margin:6px 0; color:var(--accent);'>📝 My Colorful Journal</h1><p style='color:var(--muted); margin:0;'>Write. Reflect. Remember — now in light & dark (soft grey) themes.</p></div></div>", unsafe_allow_html=True)

# --- Layout: two columns on large screens, single column on small screens ---
with st.container():
    left, right = st.columns([2, 1])

    with left:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<h3 style='margin-top:0; color:var(--text)'>Create a New Entry</h3>", unsafe_allow_html=True)
        title = st.text_input("Title", key='title_input')
        content = st.text_area("What's on your mind?", key='content_input')
        col_s1, col_s2 = st.columns([1,1])
        with col_s1:
            if st.button("💾 Save Entry"):
                if title.strip() and content.strip():
                    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    st.session_state.journal_entries.append({
                        'Title': title.strip(),
                        'Content': content.strip(),
                        'Timestamp': timestamp
                    })
                    st.success(f"Entry '{title}' saved successfully!")
                else:
                    st.error("Please provide both a title and content before saving.")
        with col_s2:
            st.download_button(
                "⬇️ Export Entries (CSV)",
                data=pd.DataFrame(st.session_state.journal_entries).to_csv(index=False).encode('utf-8') if st.session_state.journal_entries else "",
                file_name='journal_entries.csv',
                mime='text/csv'
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<h4 style='margin:0 0 8px 0; color:var(--text)'>🔎 Search</h4>", unsafe_allow_html=True)
        search_term = st.text_input("Search by title or content", key='search_input')
        st.markdown("</div>", unsafe_allow_html=True)

# --- Results / Entries Display ---
st.markdown("<div class='container'>", unsafe_allow_html=True)
results = []
if search_term and search_term.strip():
    q = search_term.strip().lower()
    results = [e for e in st.session_state.journal_entries if q in e['Title'].lower() or q in e['Content'].lower()]
else:
    results = st.session_state.journal_entries

if results:
    for entry in reversed(results):
        st.markdown(
            f"<div class='entry-card card'><div class='entry-title'>{entry['Title']}</div><div class='entry-content'>{entry['Content']}</div><div class='timestamp'>🕒 {entry['Timestamp']}</div></div>",
            unsafe_allow_html=True
        )
else:
    st.info("No entries found. Start by adding your first journal entry!")

st.markdown("</div>", unsafe_allow_html=True)

# --- Small script to help ensure body vars applied immediately when toggling theme ---
# (Streamlit re-runs script on interactions, so this keeps the theme in sync.)

# --- End of app ---
