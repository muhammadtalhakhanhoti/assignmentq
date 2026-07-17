# %% [markdown]
# # NLP Assignment 2 (CLO 1)
# **Course:** Natural Language Processing — BSAI-6
# **Instructor:** Sultan Haider
# **Student:** Muhammad Talha Khan | **Roll No:** 0051
#
# This notebook implements the complete pipeline required by the assignment:
# PDF text extraction, regex-based preprocessing, feature extraction
# (One-Hot Encoding and TF-IDF), and an interactive Plotly visualization
# of TF-IDF scores.
#
# **Source document:** *Pride and Prejudice* by Jane Austen — Project
# Gutenberg EBook #1342 (public domain, 292 pages, compiled to PDF for
# this assignment).

# %%
import re
import string
import os
from pathlib import Path
from collections import Counter

import numpy as np
import pandas as pd

import PyPDF2
import pdfplumber

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

from sklearn.preprocessing import OneHotEncoder
from sklearn.feature_extraction.text import TfidfVectorizer

import plotly.express as px
import plotly.graph_objects as go

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

PDF_PATH = "pdf/selected_pdf.pdf"
OUT_DIR = Path("output")
OUT_DIR.mkdir(exist_ok=True)

# %% [markdown]
# ## Q1(a): PDF Reading and Text Extraction
#
# The selected PDF (`pdf/selected_pdf.pdf`) contains **292 pages**, well
# above the 100-page minimum required by the assignment. It is read using
# both `PyPDF2` (fast page-count / extraction) and `pdfplumber` (used
# later for cross-checking extraction quality).

# %%
with open(PDF_PATH, "rb") as f:
    reader = PyPDF2.PdfReader(f)
    total_pages = len(reader.pages)
    print(f"Total number of pages in PDF: {total_pages}")

    all_text_pages = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        all_text_pages.append(page_text)

full_text = "\n".join(all_text_pages)

print("\n--- Sample extracted text (first 800 characters) ---\n")
print(full_text[:800])

print(f"\nLength of extracted text (characters): {len(full_text)}")
print(f"Length of extracted text (words, approx): {len(full_text.split())}")

# %%
# Cross-check a couple of pages with pdfplumber
with pdfplumber.open(PDF_PATH) as pdf:
    print("pdfplumber page count:", len(pdf.pages))
    sample_page = pdf.pages[10].extract_text()
    print("\n--- Sample text from page 11 (pdfplumber) ---\n")
    print(sample_page[:500])

# %% [markdown]
# ## Q1(b): Text Preprocessing
#
# All preprocessing steps below use **regular expressions** where
# required, and every step's output is displayed on a representative
# sample so the transformation is visible, while word/stopword counts
# are computed over the **full extracted text**.

# %%
sample_raw = full_text[2000:2500]
print("RAW SAMPLE:\n", sample_raw)

# %% [markdown]
# ### Step 1 — Lowercase

# %%
text_lower = full_text.lower()
sample_lower = text_lower[2000:2500]
print("LOWERCASED SAMPLE:\n", sample_lower)

# %% [markdown]
# ### Step 2 — Remove numbers (Regex)
# Pattern used: `r"\d+"`

# %%
text_no_numbers = re.sub(r"\d+", "", text_lower)
print("Regex pattern:", r"\d+")
print("\nAFTER NUMBER REMOVAL SAMPLE:\n", text_no_numbers[2000:2500])

# %% [markdown]
# ### Step 3 — Remove special symbols (Regex)
# Pattern used: `r"[^a-zA-Z\s.,!?']"` (keep letters, whitespace, and
# basic sentence punctuation for now — punctuation is stripped fully in
# the next dedicated step)

# %%
text_no_symbols = re.sub(r"[^a-zA-Z\s.,!?']", "", text_no_numbers)
print("Regex pattern:", r"[^a-zA-Z\s.,!?']")
print("\nAFTER SPECIAL SYMBOL REMOVAL SAMPLE:\n", text_no_symbols[2000:2500])

# %% [markdown]
# ### Step 4 — Remove extra spaces (Regex)
# Pattern used: `r"\s+"` → single space

# %%
text_no_extra_spaces = re.sub(r"\s+", " ", text_no_symbols).strip()
print("Regex pattern:", r"\s+")
print("\nAFTER EXTRA SPACE REMOVAL SAMPLE:\n", text_no_extra_spaces[2000:2500])

# %% [markdown]
# ### Step 5 — Remove punctuation

# %%
translator = str.maketrans("", "", string.punctuation)
text_no_punct = text_no_extra_spaces.translate(translator)
print("AFTER PUNCTUATION REMOVAL SAMPLE:\n", text_no_punct[2000:2500])

# %% [markdown]
# ### Step 6 — Tokenization

# %%
tokens = word_tokenize(text_no_punct)
print(f"Total tokens produced: {len(tokens)}")
print("First 30 tokens:", tokens[:30])

with open(OUT_DIR / "tokens.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(tokens))

# %% [markdown]
# ### Step 7 & 8 — Stop word removal + total stop word count

# %%
stop_words = set(stopwords.words("english"))
stopword_count = sum(1 for t in tokens if t in stop_words)
print(f"Total stop words found in text: {stopword_count}")

# %% [markdown]
# ### Step 9 — Valid word count after stop word removal

# %%
valid_words = [t for t in tokens if t not in stop_words and t.isalpha()]
print(f"Total valid words after stop word removal: {len(valid_words)}")
print("First 30 valid words:", valid_words[:30])

with open(OUT_DIR / "cleaned_text.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(valid_words))

# %% [markdown]
# ### Step 10 — Stemming (Porter Stemmer)

# %%
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(w) for w in valid_words]
print("First 30 stemmed words:", stemmed_words[:30])

with open(OUT_DIR / "stemmed_words.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(stemmed_words))

# %% [markdown]
# ### Step 11 — Lemmatization (WordNet Lemmatizer)

# %%
lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(w) for w in valid_words]
print("First 30 lemmatized words:", lemmatized_words[:30])

with open(OUT_DIR / "lemmatized_words.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(lemmatized_words))

# %% [markdown]
# ## Q1(c): Feature Extraction
#
# ### 1. One Hot Encoding
#
# One-hot encoding is applied to the cleaned valid words. Since the
# corpus has thousands of unique words, we encode the first 300 valid
# tokens (a representative slice) using `sklearn.preprocessing.OneHotEncoder`
# and display the result as a DataFrame (first 20 rows, first 20 columns).

# %%
sample_words_for_ohe = np.array(valid_words[:300]).reshape(-1, 1)

encoder = OneHotEncoder(sparse_output=False)
one_hot_matrix = encoder.fit_transform(sample_words_for_ohe)
one_hot_columns = encoder.categories_[0]

one_hot_df = pd.DataFrame(one_hot_matrix, columns=one_hot_columns)
print("One-Hot Encoding matrix shape:", one_hot_df.shape)
print("\nFirst 20 rows, first 20 columns:\n")
print(one_hot_df.iloc[:20, :20])

# %% [markdown]
# ### 2. TF-IDF
#
# TF-IDF requires a *collection* of documents to be meaningful, so each
# **chapter** of the book is treated as one document, giving a natural
# multi-document corpus derived directly from the source PDF.

# %%
raw_pages_text = full_text
chapter_splits = re.split(r"Chapter\s+\d+", raw_pages_text)
chapter_docs = [c.strip() for c in chapter_splits if len(c.strip()) > 200]
print(f"Number of chapter-documents built for TF-IDF: {len(chapter_docs)}")

tfidf_vectorizer = TfidfVectorizer(stop_words="english", max_features=500)
tfidf_matrix = tfidf_vectorizer.fit_transform(chapter_docs)

feature_names = tfidf_vectorizer.get_feature_names_out()
print(f"\nNumber of TF-IDF feature names: {len(feature_names)}")
print("Sample feature names:", list(feature_names[:20]))

tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=feature_names)
print("\nTF-IDF DataFrame shape:", tfidf_df.shape)
print("\nFirst 20 rows:\n")
print(tfidf_df.iloc[:20, :10])

# %% [markdown]
# ## Q1(d): TF-IDF Scatter Plot (Plotly only)
#
# We take the average TF-IDF score of each word across all chapter
# documents and plot the top 40 scoring words as an interactive scatter
# plot.

# %%
mean_tfidf = tfidf_df.mean(axis=0).sort_values(ascending=False)
top_words = mean_tfidf.head(40)

plot_df = pd.DataFrame({"word": top_words.index, "tfidf_score": top_words.values})

fig = go.Figure(
    data=go.Scatter(
        x=plot_df["word"],
        y=plot_df["tfidf_score"],
        mode="markers",
        marker=dict(
            size=12,
            color=plot_df["tfidf_score"],
            colorscale="Viridis",
            showscale=True,
            colorbar=dict(title="TF-IDF"),
        ),
        text=plot_df["word"],
        hovertemplate="<b>%{text}</b><br>TF-IDF Score: %{y:.4f}<extra></extra>",
    )
)

fig.update_layout(
    title="Top 40 Words by Average TF-IDF Score — Pride and Prejudice",
    xaxis_title="Words",
    yaxis_title="TF-IDF Scores",
    xaxis_tickangle=-45,
    template="plotly_white",
    width=1100,
    height=600,
)

fig.show()
fig.write_image("screenshots/plotly.png", scale=2)

# %% [markdown]
# ## Summary
#
# | Step | Output |
# |---|---|
# | PDF pages | 292 |
# | Total tokens | see above |
# | Stop words removed | see above |
# | Valid words | see above |
# | TF-IDF vocabulary size | 500 (max_features) |
# | Chapter documents | see above |
#
# All intermediate outputs (`cleaned_text.txt`, `tokens.txt`,
# `stemmed_words.txt`, `lemmatized_words.txt`) are saved under `output/`.
