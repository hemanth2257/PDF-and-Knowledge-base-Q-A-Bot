"""Create a two-page fictional approved sample PDF, then extract and compare its text."""
from pathlib import Path
from reportlab.pdfgen import canvas
from pypdf import PdfReader
ROOT = Path(__file__).parent
pdf_path = ROOT / "data" / "fictional_handbook_sample.pdf"
c = canvas.Canvas(str(pdf_path))
c.setFont("Helvetica", 12)
c.drawString(72, 760, "FICTIONAL HANDBOOK — PAGE 1")
c.drawString(72, 720, "Library hours: Monday to Friday, 9 AM to 6 PM.")
c.drawString(72, 700, "Students may borrow up to three books for fourteen days.")
c.drawString(72, 680, "Reference books must remain inside the library.")
c.showPage()
c.setFont("Helvetica", 12)
c.drawString(72, 760, "FICTIONAL HANDBOOK — PAGE 2")
c.drawString(72, 720, "Students should bring a hall ticket and college ID to examinations.")
c.drawString(72, 700, "Arrive at least thirty minutes before the examination.")
c.drawString(72, 680, "For timetable corrections, contact the Examination Cell.")
c.save()

reader = PdfReader(str(pdf_path))
extracted = []
for i, page in enumerate(reader.pages[:2], start=1):
    text = page.extract_text() or ""
    extracted.append(text)
    print(f"--- Extracted page {i} ---")
    print(text)
print("Visual comparison notes:")
print("- Compare the printed page headings and three lines on each page with extracted text above.")
print("- Expected: all six body lines and both page headings should be present.")
print("- Watch for line-break differences; PDF extraction may normalize layout.")
print("- Missing/malformed content: record any absent glyphs or merged lines observed on your machine.")
(ROOT/"outputs").mkdir(exist_ok=True)
(ROOT/"outputs"/"pdf_extracted_text.txt").write_text("\n\n".join(extracted), encoding="utf-8")
