
import io
import json
import pandas as pd
import streamlit as st
from contextlib import redirect_stdout

# 👉 this imports YOUR function exactly as you wrote it
from openai_helper import extract_financial_data

st.set_page_config(page_title="Financial Extractor", layout="wide")
st.title("🧾 Financial Data Extractor")

left, right = st.columns([1.25, 1])

with left:
    st.subheader("Article")
    example = (
        "Meta Platforms reported second-quarter earnings that surpassed expectations as "
        "advertising revenue rebounded and costs were reduced. Revenue came in at $39.1 billion, "
        "a 16% increase from a year earlier and higher than the $36.5 billion forecast. "
        "Net income surged to $11.6 billion, or $4.78 per share, compared to $7.8 billion, "
        "or $2.98 per share, last year."
    )
    article = st.text_area(
        "Paste a news article here:",
        value=example,
        height=420,
        placeholder="Paste earnings/news text..."
    )
    extract_clicked = st.button("🔍 Extract")

with right:
    st.subheader("Extracted Table")
    table_placeholder = st.empty()
    raw_placeholder = st.empty()

def to_table(df_dict: dict) -> pd.DataFrame:
    rows = [
        ("Company name", df_dict.get("company_name", "")),
        ("Stock symbol", df_dict.get("Stock Symbol", "")),
        ("Revenue", df_dict.get("Revenue", "")),
        ("Net income", df_dict.get("Net Income", "")),
        ("EPS", df_dict.get("EPS", "")),
    ]
    return pd.DataFrame(rows, columns=["Field", "Value"])

def parse_json_loose(s: str):
    """
    Try strict JSON first; if that fails, try to extract the first {...} block.
    """
    s = s.strip()
    # 1) strict
    try:
        return json.loads(s)
    except Exception:
        pass
    # 2) find first JSON object in text
    start = s.find("{")
    end = s.rfind("}")
    if start != -1 and end != -1 and end > start:
        try:
            return json.loads(s[start:end+1])
        except Exception:
            return None
    return None

if extract_clicked:
    if not article.strip():
        st.warning("Please paste a news article on the left.")
    else:
        # Capture the printed JSON from your helper
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                extract_financial_data(article)
        except Exception as e:
            st.error(f"Error while calling extract_financial_data: {e}")
            st.stop()

        raw = buf.getvalue().strip()
        raw_placeholder.markdown("**Raw model output:**")
        raw_placeholder.code(raw)

        data = parse_json_loose(raw) or {}
        # Ensure keys exist to avoid KeyErrors
        for k in ["company_name", "Stock Symbol", "Revenue", "Net Income", "EPS"]:
            data.setdefault(k, "")

        df = to_table(data)
        table_placeholder.table(df)
else:
    # Show an empty table on first load
    df = pd.DataFrame(
        [("Company name", ""), ("Stock symbol", ""), ("Revenue", ""), ("Net income", ""), ("EPS", "")],
        columns=["Field", "Value"]
    )
    table_placeholder.table(df)
