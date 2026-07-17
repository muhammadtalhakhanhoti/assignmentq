# NLP Assignment 2 (CLO 1) — PDF Text Processing, Feature Extraction & Visualization

**Course:** Natural Language Processing — BSAI-6
**Instructor:** Sultan Haider
**Student:** Muhammad Talha Khan | **Roll No:** 0051
**Institution:** Shifa Tameer-e-Millat University, Shifa School of Computing

## Project Overview

This project implements the full pipeline required by Assignment 2:

1. **PDF Reading & Text Extraction** — reads a 292-page public-domain PDF
   (*Pride and Prejudice* by Jane Austen, Project Gutenberg EBook #1342)
   using `PyPDF2` and `pdfplumber`.
2. **Text Preprocessing** — lowercasing, regex-based number/symbol/space
   removal, punctuation removal, tokenization, stop word removal,
   stemming, and lemmatization, with the regex patterns and outputs
   shown at every step.
3. **Feature Extraction** — One-Hot Encoding (`sklearn.preprocessing.OneHotEncoder`)
   and TF-IDF (`sklearn.feature_extraction.text.TfidfVectorizer`), each
   displayed as a `pandas` DataFrame.
4. **Visualization** — an interactive Plotly scatter plot of the top
   TF-IDF-scoring words.

## Libraries Used

`pandas`, `numpy`, `PyPDF2`, `pdfplumber`, `re`, `string`, `nltk`,
`scikit-learn`, `plotly`, `kaleido`, `collections`, `os`, `pathlib`

## Folder Structure

```
NLP_Assignment/
├── Assignment.ipynb        # Executed Jupyter notebook (no errors)
├── assignment.py           # Same pipeline as a plain Python script
├── requirements.txt
├── README.md
├── report.docx              # Full project report
├── screenshots/             # Screenshots of every required output
├── pdf/
│   ├── selected_pdf.pdf      # 292-page source PDF
│   └── source_text.txt       # Public-domain source text (Gutenberg #1342)
└── output/
    ├── cleaned_text.txt
    ├── tokens.txt
    ├── stemmed_words.txt
    └── lemmatized_words.txt
```

## Installation

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m nltk.downloader punkt punkt_tab stopwords wordnet omw-1.4
```

## How to Run

**As a notebook:**
```bash
jupyter notebook Assignment.ipynb
```

**As a script:**
```bash
python assignment.py
```

Both read `pdf/selected_pdf.pdf` and write intermediate files to `output/`
and the Plotly chart image to `screenshots/plotly.png`.

## Outputs

- Total pages, sample text, and extracted text length (Q1a)
- Every preprocessing step's regex pattern and sample output (Q1b)
- One-Hot Encoding and TF-IDF DataFrames (Q1c)
- Interactive Plotly scatter plot of TF-IDF scores (Q1d)

## GitHub Instructions

1. `git init` (already initialized in this project with an incremental
   commit history reflecting each build stage).
2. Create a **public** repository on GitHub.
3. `git remote add origin <your-repo-url>`
4. `git push -u origin main`
5. Replace `screenshots/github.png` with a real screenshot of the
   uploaded repository.

## Kaggle Instructions

1. Create a new Kaggle Notebook.
2. Upload `pdf/selected_pdf.pdf` as a Kaggle Dataset (or re-download it
   using the source URL in `pdf/source_text.txt`'s header).
3. Upload `Assignment.ipynb` or copy `assignment.py`'s cells in.
4. Update `PDF_PATH` to the Kaggle input path (e.g. `/kaggle/input/...`).
5. Run all cells and confirm no errors.
6. Replace `screenshots/kaggle.png` with a real screenshot of the
   successful run, and set the notebook to **Public**.

## Screenshots

See the `screenshots/` folder for: PDF reading, total pages, sample
text, regex preprocessing output, stop word count, valid word count,
stemming, lemmatization, one-hot encoding, TF-IDF, and the Plotly
scatter plot. `github.png` and `kaggle.png` are placeholders to be
replaced with real proof once the repo is pushed and the Kaggle
notebook is run.

## Data Source

*Pride and Prejudice* by Jane Austen — Project Gutenberg EBook #1342,
public domain in the United States. Full license terms:
https://www.gutenberg.org/policy/license.html
