import streamlit as st
import pandas as pd

from keyword_extractor import extract_keywords


st.set_page_config(
    page_title="Automatic Keyword Extractor",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Automatic Keyword Extraction Using NLP")
st.write(
    "Extract important keywords and keyphrases from "
    "articles, notes, research papers, and other text."
)

st.info(
    "This application uses YAKE, a statistical NLP algorithm. "
    "It does not require model training or a labelled dataset."
)

# Sidebar settings
st.sidebar.header("Extraction Settings")

num_keywords = st.sidebar.slider(
    "Number of keywords",
    min_value=5,
    max_value=30,
    value=10,
    step=5
)

max_phrase_words = st.sidebar.slider(
    "Maximum words per phrase",
    min_value=1,
    max_value=5,
    value=3
)

st.sidebar.markdown("---")
st.sidebar.caption("Algorithm: YAKE")
st.sidebar.caption("Language: English")
st.sidebar.caption("Framework: Streamlit")

# Example text
sample_text = (
    "Artificial Intelligence is transforming modern technology. "
    "Machine learning enables computers to learn patterns from data. "
    "Deep learning uses neural networks to solve complex problems. "
    "Natural Language Processing helps computers understand human "
    "language. NLP applications include text classification, sentiment "
    "analysis, machine translation, and automatic keyword extraction. "
    "Data science combines statistics, programming, and machine learning "
    "to discover useful insights from large datasets."
)

if st.button("Load Sample Text"):
    st.session_state["input_text"] = sample_text

# Main input area
text = st.text_area(
    "Enter your text below",
    value=st.session_state.get("input_text", ""),
    height=250,
    placeholder="Paste an article or paragraph here..."
)

if st.button("Extract Keywords", type="primary"):
    if not text.strip():
        st.warning("Please enter some text before extracting keywords.")

    elif len(text.split()) < 5:
        st.warning("Please enter at least five words for a useful result.")

    else:
        try:
            with st.spinner("Analyzing text and extracting keywords..."):
                results = extract_keywords(
                    text,
                    max_keywords=num_keywords,
                    max_ngram_size=max_phrase_words
                )

            if results:
                st.session_state["results"] = results
                st.session_state["processed_text"] = text
            else:
                st.warning("No keywords were extracted.")

        except Exception as error:
            st.error(f"An error occurred: {error}")

# Display the latest results
if st.session_state.get("results"):
    results = st.session_state["results"]
    df = pd.DataFrame(results)

    st.subheader("Extracted Keywords")

    col1, col2 = st.columns(2)

    col1.metric("Keywords Extracted", len(results))
    col2.metric(
        "Input Word Count",
        len(st.session_state["processed_text"].split())
    )

    st.caption(
        "Results are ranked by YAKE's relevance score. "
        "Lower scores generally indicate more relevant keywords."
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Keywords as CSV",
        data=csv_data,
        file_name="extracted_keywords.csv",
        mime="text/csv"
    )

    keyword_list = "\n".join(
        f"{i}. {item['keyword']} (score: {item['score']})"
        for i, item in enumerate(results, start=1)
    )

    st.download_button(
        label="Download Keywords as TXT",
        data=keyword_list,
        file_name="extracted_keywords.txt",
        mime="text/plain"
    )

st.markdown("---")
st.caption(
    "NLP Mini Project | Automatic Keyword Extraction | "
    "Python, YAKE and Streamlit"
)
