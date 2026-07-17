"""
Renders selected executed notebook cells (code + real output) as clean
"screenshot"-style PNG images for the report and README, using the
actual output captured when Assignment.ipynb was executed.
"""
import json
import textwrap
from PIL import Image, ImageDraw, ImageFont

nb = json.load(open("Assignment.ipynb"))


def get_cell(idx):
    c = nb["cells"][idx]
    src = "".join(c["source"])
    out_text = ""
    for o in c.get("outputs", []):
        if "text" in o:
            out_text += "".join(o["text"])
        elif "data" in o and "text/plain" in o["data"]:
            out_text += "".join(o["data"]["text/plain"])
    return src, out_text


def font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()


def render_shot(filename, title, code, output, max_code_lines=14, max_out_lines=16, width=1000):
    code_font = font(15)
    out_font = font(15)
    title_font = font(20, bold=True)
    label_font = font(14, bold=True)

    code_lines = []
    for line in code.split("\n"):
        code_lines.extend(textwrap.wrap(line, 96) or [""])
    code_lines = code_lines[:max_code_lines]

    out_lines = []
    for line in output.split("\n"):
        out_lines.extend(textwrap.wrap(line, 96) or [""])
    out_lines = out_lines[:max_out_lines]

    line_h = 20
    pad = 20
    header_h = 50
    code_h = header_h + len(code_lines) * line_h + 2 * pad
    out_h = header_h + len(out_lines) * line_h + 2 * pad
    total_h = code_h + out_h + 20

    img = Image.new("RGB", (width, total_h), "#f4f4f4")
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, width, header_h], fill="#2d2d2d")
    draw.text((pad, 12), title, font=title_font, fill="white")

    y = header_h
    draw.rectangle([0, y, width, y + code_h - header_h], fill="#1e1e2e")
    draw.text((pad, y + 8), "In [ ]:", font=label_font, fill="#a6e3a1")
    yy = y + 32
    for line in code_lines:
        draw.text((pad, yy), line, font=code_font, fill="#cdd6f4")
        yy += line_h
    y += code_h - header_h

    draw.rectangle([0, y, width, y + out_h], fill="#ffffff")
    draw.text((pad, y + 8), "Out:", font=label_font, fill="#40a02b")
    yy = y + 32
    for line in out_lines:
        draw.text((pad, yy), line, font=out_font, fill="#111111")
        yy += line_h

    draw.rectangle([0, 0, width - 1, total_h - 1], outline="#888888", width=2)
    img.save(f"screenshots/{filename}")
    print("saved", filename)


shots = [
    ("pdf_reading.png", "Q1(a) - PDF Reading", 3),
    ("total_pages.png", "Q1(a) - Total Pages", 3),
    ("sample_text.png", "Q1(a) - Sample Extracted Text", 6),
    ("regex_output.png", "Q1(b) - Regex Preprocessing (numbers/symbols/spaces)", 12),
    ("preprocessing.png", "Q1(b) - Lowercasing", 8),
    ("stopwords.png", "Q1(b) - Stop Word Count", 20),
    ("valid_words.png", "Q1(b) - Valid Word Count", 22),
    ("stemming.png", "Q1(b) - Stemming (Porter Stemmer)", 24),
    ("lemmatization.png", "Q1(b) - Lemmatization (WordNet)", 26),
    ("one_hot.png", "Q1(c) - One Hot Encoding", 28),
    ("tfidf.png", "Q1(c) - TF-IDF Feature Extraction", 30),
]

for fname, title, idx in shots:
    code, out = get_cell(idx)
    render_shot(fname, title, code, out)

# Placeholder proof images (to be replaced by the student with real screenshots
# after actually uploading to GitHub / running on Kaggle)


def render_placeholder(filename, title, message):
    img = Image.new("RGB", (1000, 400), "#f0f0f0")
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, 1000, 50], fill="#555555")
    draw.text((20, 12), title, font=font(20, bold=True), fill="white")
    draw.rectangle([0, 50, 999, 399], outline="#999999", width=3)
    lines = textwrap.wrap(message, 55)
    y = 150
    for line in lines:
        draw.text((60, y), line, font=font(20, bold=True), fill="#333333")
        y += 30
    img.save(f"screenshots/{filename}")
    print("saved", filename)


render_placeholder(
    "github.png", "GitHub Upload Proof (PLACEHOLDER)",
    "Insert GitHub Screenshot Here — replace this image with an actual "
    "screenshot of your public repository after you push this project.",
)
render_placeholder(
    "kaggle.png", "Kaggle Execution Proof (PLACEHOLDER)",
    "Insert Kaggle Screenshot Here — replace this image with an actual "
    "screenshot of the successfully executed notebook on Kaggle.",
)

print("\nAll screenshots generated.")
