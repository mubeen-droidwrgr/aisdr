from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted, Table, TableStyle, PageBreak

root = Path(r"c:\Users\MohdMubeen\OneDrive - NetCom Learning\Desktop\sellbird-main")
source = root / "SELLBIRD_LOCAL_SETUP_GUIDE.md"
out = root / "SELLBIRD_LOCAL_SETUP_GUIDE.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="GuideTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=22, leading=26, textColor=colors.HexColor("#183153"), spaceAfter=16))
styles.add(ParagraphStyle(name="GuideHeading", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=14, leading=17, textColor=colors.HexColor("#183153"), spaceBefore=12, spaceAfter=8))
styles.add(ParagraphStyle(name="GuideSubheading", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=colors.HexColor("#264A72"), spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="GuideBody", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.5, leading=13, textColor=colors.HexColor("#222222"), spaceAfter=6))
styles.add(ParagraphStyle(name="GuideCode", parent=styles["Code"], fontName="Courier", fontSize=8, leading=10, leftIndent=10, rightIndent=10, borderPadding=7, backColor=colors.HexColor("#F2F4F7"), borderColor=colors.HexColor("#D6DCE4"), borderWidth=0.5, borderRadius=4, textColor=colors.HexColor("#17202A"), spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle(name="GuideBullet", parent=styles["GuideBody"], leftIndent=14, firstLineIndent=-8, bulletIndent=4))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#667085"))
    canvas.drawString(doc.leftMargin, 0.45 * inch, "Sellbird Local Setup Guide")
    canvas.drawRightString(letter[0] - doc.rightMargin, 0.45 * inch, str(doc.page))
    canvas.restoreState()


doc = SimpleDocTemplate(str(out), pagesize=letter, rightMargin=0.62*inch, leftMargin=0.62*inch, topMargin=0.60*inch, bottomMargin=0.60*inch, title="Sellbird Local Setup Guide")
story = []
lines = source.read_text(encoding="utf-8").splitlines()
in_code = False
code_lines = []

for line in lines:
    if line.strip().startswith("```"):
        if in_code:
            story.append(Preformatted("\n".join(code_lines).rstrip(), styles["GuideCode"]))
            code_lines = []
            in_code = False
        else:
            in_code = True
        continue

    if in_code:
        code_lines.append(line)
        continue

    if not line.strip():
        continue

    if line.startswith("# "):
        story.append(Paragraph(escape(line[2:].strip()), styles["GuideTitle"]))
    elif line.startswith("## "):
        story.append(Paragraph(escape(line[3:].strip()), styles["GuideHeading"]))
    elif line.startswith("### "):
        story.append(Paragraph(escape(line[4:].strip()), styles["GuideSubheading"]))
    elif line.startswith("- [ ]"):
        text = escape(line.replace("- [ ]", "☐", 1).strip())
        story.append(Paragraph(text, styles["GuideBullet"]))
    elif line.startswith("- "):
        text = escape(line[2:].strip())
        story.append(Paragraph("• " + text, styles["GuideBullet"]))
    else:
        story.append(Paragraph(escape(line.strip()).replace("  ", "&nbsp;&nbsp;"), styles["GuideBody"]))

if in_code:
    story.append(Preformatted("\n".join(code_lines).rstrip(), styles["GuideCode"]))

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(out)
print(out.stat().st_size)
