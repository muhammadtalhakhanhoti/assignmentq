"""
Builds pdf/selected_pdf.pdf from the public domain text of
"Pride and Prejudice" by Jane Austen (Project Gutenberg EBook #1342).
Source obtained from the GITenberg GitHub mirror of Project Gutenberg.
"""
import re
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

with open("pdf/source_text.txt", "r", encoding="utf-8", errors="ignore") as f:
    raw = f.read()

# Trim Project Gutenberg boilerplate header/footer
start_marker = "*** START OF THIS PROJECT GUTENBERG EBOOK"
end_marker = "*** END OF THIS PROJECT GUTENBERG EBOOK"
start_idx = raw.find(start_marker)
end_idx = raw.find(end_marker)
body = raw[start_idx + len(start_marker): end_idx if end_idx != -1 else None]
body = body.replace("\r\n", "\n")

# Split into chapters on lines like "Chapter 1"
chunks = re.split(r"\n\s*Chapter\s+(\d+)\s*\n", body)
# chunks[0] is front matter (title etc.), then alternating chapter_num, chapter_text

styles = getSampleStyleSheet()
title_style = ParagraphStyle("TitlePage", parent=styles["Title"], fontSize=26, spaceAfter=20, alignment=TA_CENTER)
subtitle_style = ParagraphStyle("Subtitle", parent=styles["Normal"], fontSize=14, alignment=TA_CENTER, spaceAfter=10)
chapter_style = ParagraphStyle("Chapter", parent=styles["Heading1"], fontSize=18, spaceAfter=18, spaceBefore=6)
body_style = ParagraphStyle("Body", parent=styles["Normal"], fontSize=11.5, leading=16, alignment=TA_JUSTIFY, spaceAfter=10)

doc = SimpleDocTemplate(
    "pdf/selected_pdf.pdf",
    pagesize=LETTER,
    leftMargin=1 * inch, rightMargin=1 * inch,
    topMargin=1 * inch, bottomMargin=1 * inch,
    title="Pride and Prejudice",
    author="Jane Austen",
)

story = []
story.append(Spacer(1, 2 * inch))
story.append(Paragraph("PRIDE AND PREJUDICE", title_style))
story.append(Paragraph("by Jane Austen", subtitle_style))
story.append(Spacer(1, 0.5 * inch))
story.append(Paragraph(
    "Source: Project Gutenberg EBook #1342 (public domain). "
    "This PDF was compiled from the plain-text edition for use as the "
    "input document in NLP Assignment 2 (PDF Reading and Text Extraction).",
    subtitle_style,
))
story.append(PageBreak())

i = 1
while i < len(chunks) - 1:
    chapter_num = chunks[i]
    chapter_text = chunks[i + 1]
    story.append(Paragraph(f"Chapter {chapter_num}", chapter_style))
    paras = [p.strip() for p in chapter_text.split("\n\n") if p.strip()]
    for p in paras:
        p_clean = " ".join(p.split())
        p_clean = p_clean.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        story.append(Paragraph(p_clean, body_style))
    story.append(PageBreak())
    i += 2

doc.build(story)
print("PDF built.")
