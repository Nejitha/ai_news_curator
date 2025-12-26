import os
import streamlit as st
import feedparser
from openai import OpenAI

# ================= OPENAI CLIENT =================
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



# ================= PAGE SETUP =================
st.set_page_config(
    page_title="AI News Curator",
    page_icon="📰",
    layout="wide"
)

st.title("📰 AI Personal News Curator")
st.write("Latest news summarized by AI ")

# ================= CATEGORY INPUT =================
category = st.selectbox(
    "Choose a topic",
    ["technology", "business", "sports", "science", "health", "entertainment"]
)

# ================= BUTTON =================
if st.button("Get News"):

    st.info("Fetching news articles... Please wait")

    rss_url = (
        f"https://news.google.com/rss/search?"
        f"q={category}&hl=en-IN&gl=IN&ceid=IN:en"
    )

    feed = feedparser.parse(rss_url)

    if not feed.entries:
        st.error("No articles found.")
        st.stop()

    st.success(f"Found {len(feed.entries[:10])} articles. Summarizing with AI...")

    # ================= AI SUMMARIZATION =================
    for i, entry in enumerate(feed.entries[:10], 1):

        prompt = f"""
        Summarize the following news headline in 2–3 simple sentences.

        Headline: {entry.title}
        """

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful news summarizer."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=120,
                temperature=0.4
            )

            summary = response.choices[0].message.content

        except Exception as e:
            summary = f"AI error: {e}"

        # ================= DISPLAY =================
        with st.container():
            st.markdown(f"### {i}. {entry.title}")
            st.write(summary)
            st.markdown(f"[Read full article]({entry.link})")
            st.markdown("---")
