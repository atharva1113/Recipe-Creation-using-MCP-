import streamlit as st
import json
import pandas as pd
import ollama

# =========================
# OLLAMA FUNCTION (FIXED)
# =========================
def ask_ollama(query):
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": """
You are a restaurant data API.

Return ONLY valid JSON.

STRICT FORMAT:
[
  {
    "name": "string",
    "rating": number,
    "location": "string",
    "cuisine": "string"
  }
]

RULES:
- Always include ALL fields
- If rating unknown → use 0
- If location unknown → use "Unknown"
- No explanations
- No markdown
- No extra text
"""
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    return response["message"]["content"]


# =========================
# MCP WRAPPER (PLACEHOLDER)
# =========================
def call_mcp(query):
    return ask_ollama(query)


# =========================
# STREAMLIT UI
# =========================
st.title("🍽️ AI Restaurant Finder")

query = st.text_input("Enter query (e.g., Indian restaurants in Austin)")

if st.button("Search"):

    if not query:
        st.warning("Please enter a query")
    else:
        with st.spinner("Fetching restaurants..."):

            result = call_mcp(query)

            # =========================
            # SAFE JSON PARSE
            # =========================
            try:
                data = json.loads(result)

                # =========================
                # TABLE VIEW
                # =========================
                st.subheader("📊 Overview")
                df = pd.DataFrame(data)
                st.dataframe(df, use_container_width=True)

                # =========================
                # CARD VIEW
                # =========================
                st.subheader("🍽️ Top Picks")

                for r in data:
                    st.markdown(f"""
                    ### 🍛 {r.get('name', 'N/A')}
                    ⭐ **Rating:** {r.get('rating', 0)}
                    📍 **Location:** {r.get('location', 'Unknown')}
                    🍽️ **Cuisine:** {r.get('cuisine', 'Unknown')}
                    ---
                    """)

            except Exception as e:
                st.error("Failed to parse model output as JSON")

                st.write("Raw output:")
                st.code(result)

                st.exception(e)