const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, PageBreak,
  Table, TableRow, TableCell, WidthType, ImageRun, AlignmentType,
  ShadingType, TableOfContents, BorderStyle, PositionalTab,
  PositionalTabAlignment, PositionalTabLeader,
} = require("docx");

const PAGE_W = 12240, PAGE_H = 15840; // Letter, DXA

function img(path, dispWidth) {
  const buf = fs.readFileSync(path);
  const sizes = JSON.parse(fs.readFileSync("img_sizes.json"));
  const [w, h] = sizes[path.split("/").pop()];
  const dispHeight = Math.round((dispWidth * h) / w);
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 200, after: 200 },
    children: [new ImageRun({ data: buf, transformation: { width: dispWidth, height: dispHeight }, type: "png" })],
  });
}

function h1(text) {
  return new Paragraph({ text, heading: HeadingLevel.HEADING_1, spacing: { before: 400, after: 200 } });
}
function h2(text) {
  return new Paragraph({ text, heading: HeadingLevel.HEADING_2, spacing: { before: 300, after: 150 } });
}
function p(text, opts = {}) {
  return new Paragraph({ children: [new TextRun({ text, ...opts })], spacing: { after: 160 } });
}
function bullet(text) {
  return new Paragraph({ text, bullet: { level: 0 }, spacing: { after: 80 } });
}
function code(text) {
  return new Paragraph({
    children: [new TextRun({ text, font: "Consolas", size: 20 })],
    shading: { type: ShadingType.CLEAR, fill: "F0F0F0" },
    spacing: { after: 160 },
  });
}

const titlePage = [
  new Paragraph({ text: "", spacing: { before: 1000 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "SHIFA TAMEER-E-MILLAT UNIVERSITY", bold: true, size: 32 })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Shifa School of Computing", size: 26 })], spacing: { after: 600 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "NLP Assignment 2 (CLO 1)", bold: true, size: 40 })], spacing: { after: 200 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "PDF Text Processing, Feature Extraction and Visualization", size: 26, italics: true })], spacing: { after: 1000 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Student Name: Muhammad Talha Khan", size: 26 })], spacing: { after: 120 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Roll Number: 0051", size: 26 })], spacing: { after: 120 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Course: Natural Language Processing (BSAI-6)", size: 26 })], spacing: { after: 120 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Instructor: Sultan Haider", size: 26 })], spacing: { after: 1200 } }),
  new Paragraph({ children: [new PageBreak()] }),
];

const doc = new Document({
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: PAGE_H } } },
    children: [
      ...titlePage,

      h1("Table of Contents"),
      p("1. Objective"),
      p("2. Introduction"),
      p("3. Software Requirements"),
      p("4. Libraries Used"),
      p("5. Methodology"),
      p("   5.1 Q1(a) — PDF Reading and Text Extraction"),
      p("   5.2 Q1(b) — Text Preprocessing"),
      p("   5.3 Q1(c) — Feature Extraction"),
      p("   5.4 Q1(d) — Plotly Visualization"),
      p("6. Conclusion"),
      p("7. References"),
      p("8. GitHub Repository Link"),
      p("9. Kaggle Notebook Link"),
      new Paragraph({ children: [new PageBreak()] }),

      h1("1. Objective"),
      p("The objective of this assignment is to practice a complete natural language processing (NLP) text-processing pipeline on a real-world PDF document. This includes extracting text from a large PDF, applying a full suite of preprocessing techniques (with regular expressions used explicitly wherever required), performing feature extraction using One-Hot Encoding and TF-IDF, and visualizing TF-IDF values interactively using Plotly."),

      h1("2. Introduction"),
      p("Natural Language Processing requires converting unstructured, real-world documents into clean, structured, numerical representations before any machine learning model can operate on them. This project demonstrates that end-to-end journey using a genuine 292-page PDF — the full text of Jane Austen's novel Pride and Prejudice (Project Gutenberg EBook #1342, public domain) — compiled into a formatted PDF specifically for this assignment."),
      p("The pipeline covers four stages: (1) reading and extracting raw text from the PDF, (2) cleaning and normalizing that text using regex and standard NLP techniques, (3) converting the cleaned text into numerical feature representations, and (4) visualizing the resulting TF-IDF scores interactively."),

      h1("3. Software Requirements"),
      bullet("Python 3.12"),
      bullet("Jupyter Notebook / JupyterLab"),
      bullet("pip package manager"),
      bullet("A working internet connection (for downloading NLTK corpora on first run)"),

      h1("4. Libraries Used"),
      bullet("pandas, numpy — data handling and numerical operations"),
      bullet("PyPDF2, pdfplumber — PDF reading and text extraction"),
      bullet("re, string — regex-based and standard text cleaning"),
      bullet("nltk — tokenization, stop words, stemming, lemmatization"),
      bullet("scikit-learn — One-Hot Encoding and TF-IDF vectorization"),
      bullet("plotly, kaleido — interactive visualization and static image export"),
      bullet("collections, os, pathlib — utility and file-handling support"),

      h1("5. Methodology"),

      h2("5.1 Q1(a) — PDF Reading and Text Extraction"),
      p("A PDF containing 292 pages was compiled from the public-domain text of Pride and Prejudice, well above the 100-page minimum required by the assignment. The PDF was opened with PyPDF2's PdfReader, and text was extracted page by page using extract_text() and concatenated into a single string. pdfplumber was used as a second, independent extraction method to cross-check the quality of the extracted text."),
      p("The notebook reports the total page count, a sample of the extracted text, and the total length of the extracted text in both characters and words."),
      img("screenshots/pdf_reading.png", 5800),
      img("screenshots/total_pages.png", 5800),
      img("screenshots/sample_text.png", 5800),

      h2("5.2 Q1(b) — Text Preprocessing"),
      p("Every preprocessing step is applied in sequence, and its output is displayed immediately afterwards so that the effect of each transformation is visible. Regular expressions are used explicitly for number removal, special-symbol removal, and whitespace normalization, as required by the assignment."),
      h2("Lowercasing"),
      p("The entire extracted text is converted to lowercase using Python's built-in str.lower(), which ensures that word variants like 'The' and 'the' are treated identically in later steps."),
      img("screenshots/preprocessing.png", 5800),
      h2("Regex-based cleaning"),
      p("Three regex patterns are applied in sequence:"),
      code("Remove numbers:            r\"\\d+\""),
      code("Remove special symbols:    r\"[^a-zA-Z\\s.,!?']\""),
      code("Collapse extra whitespace: r\"\\s+\"  ->  single space"),
      p("Each pattern is applied with re.sub(), and the resulting text is printed to confirm the transformation took effect correctly."),
      img("screenshots/regex_output.png", 5800),
      h2("Punctuation removal, tokenization, stop words, valid words"),
      p("Remaining punctuation is stripped using str.translate() with string.punctuation. The cleaned text is then tokenized into individual words using NLTK's word_tokenize(). Stop words (common function words such as 'the', 'is', 'and') are identified using NLTK's English stopword list, and the total count of stop words found in the text is reported, followed by the count of valid (non-stopword, alphabetic) words remaining."),
      img("screenshots/stopwords.png", 5800),
      img("screenshots/valid_words.png", 5800),
      h2("Stemming and Lemmatization"),
      p("Stemming is performed using NLTK's Porter Stemmer, which crudely truncates words to their root form (e.g. 'prejudice' -> 'prejudic'). Lemmatization is performed using NLTK's WordNet Lemmatizer, which reduces words to their dictionary base form while remaining a valid word (e.g. 'prejudice' -> 'prejudice', 'running' -> 'running' as a noun or 'run' as a verb depending on POS). Both are applied to the full list of valid words, and the first 30 results of each are displayed for comparison."),
      img("screenshots/stemming.png", 5800),
      img("screenshots/lemmatization.png", 5800),

      h2("5.3 Q1(c) — Feature Extraction"),
      h2("One-Hot Encoding"),
      p("One-Hot Encoding converts categorical word tokens into binary vectors, where exactly one column is '1' for the corresponding word and all others are '0'. A representative slice of 300 cleaned, valid words was encoded using sklearn.preprocessing.OneHotEncoder, producing a sparse binary matrix that was converted into a pandas DataFrame for inspection. The table below shows the first 20 rows and first 20 columns of that DataFrame."),
      img("screenshots/one_hot.png", 5800),
      h2("TF-IDF (Term Frequency – Inverse Document Frequency)"),
      p("TF-IDF measures how important a word is to a document relative to a collection of documents (a corpus), rewarding words that are frequent in one document but rare across the collection. Because TF-IDF is inherently a multi-document technique, the 292-page PDF was split by chapter, giving 62 natural documents. sklearn.feature_extraction.text.TfidfVectorizer was fit on these chapter-documents (with English stop words removed and a 500-word vocabulary cap), producing the feature names and the TF-IDF matrix, which was then converted to a pandas DataFrame."),
      img("screenshots/tfidf.png", 5800),

      h2("5.4 Q1(d) — TF-IDF Scatter Plot Using Plotly"),
      p("Using only Plotly (no matplotlib or seaborn, as required), the mean TF-IDF score of every vocabulary word was computed across all chapter-documents, and the top 40 highest-scoring words were plotted as an interactive scatter plot. The x-axis lists the words, the y-axis shows their TF-IDF scores, and hovering over a point reveals the exact word and score. The plot uses a clear title, labeled axes, and a colour scale tied to score magnitude."),
      img("screenshots/plotly.png", 5800),

      h1("6. Conclusion"),
      p("This assignment demonstrates a complete, working NLP pipeline: reading a large real-world PDF, cleaning and normalizing its text with regex and standard NLP tooling, converting that text into two different numerical feature representations, and visualizing the resulting scores interactively. Each stage was verified against its actual executed output, giving a reproducible pipeline that can be re-run end-to-end via either the notebook or the equivalent Python script."),

      h1("7. References"),
      bullet("Austen, J. Pride and Prejudice. Project Gutenberg EBook #1342 (public domain)."),
      bullet("NLTK Documentation — https://www.nltk.org/"),
      bullet("scikit-learn Documentation — https://scikit-learn.org/"),
      bullet("Plotly Python Documentation — https://plotly.com/python/"),
      bullet("PyPDF2 Documentation — https://pypdf2.readthedocs.io/"),
      bullet("pdfplumber Documentation — https://github.com/jsvine/pdfplumber"),

      h1("8. GitHub Repository Link"),
      p("[Insert GitHub repository link here after pushing this project]"),

      h1("9. Kaggle Notebook Link"),
      p("[Insert Kaggle notebook link here after uploading and running this project]"),
    ],
  }],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync("report.docx", buf);
  console.log("report.docx written");
});
