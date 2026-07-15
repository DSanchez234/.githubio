"""
generate_resume.py
--------------------
One-off build script (not part of the live site) that generates a clean,
ATS-friendly PDF resume from the same content as index.html. Kept simple
and single-column on purpose - fancy layout can break ATS parsers, so the
web page carries the "enhanced" visual experience and this PDF stays plain.

Run with: python3 generate_resume.py
Outputs to: assets/Dennis_Sanchez_Resume.pdf
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

INK = colors.HexColor("#171A1F")
MUTED = colors.HexColor("#5B6169")
BORDER = colors.HexColor("#DBDFDA")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=20, textColor=INK, spaceAfter=2))
styles.add(ParagraphStyle("Contact", fontName="Helvetica", fontSize=9.5, textColor=MUTED, spaceAfter=12))
styles.add(ParagraphStyle("SectionHead", fontName="Helvetica-Bold", fontSize=12, textColor=INK, spaceBefore=14, spaceAfter=6))
styles.add(ParagraphStyle("JobTitle", fontName="Helvetica-Bold", fontSize=10.5, textColor=INK, spaceAfter=1))
styles.add(ParagraphStyle("JobMeta", fontName="Helvetica-Oblique", fontSize=9.5, textColor=MUTED, spaceAfter=4))
styles.add(ParagraphStyle("ResumeBullet", fontName="Helvetica", fontSize=9.7, textColor=INK, leftIndent=14, spaceAfter=3, leading=13))
styles.add(ParagraphStyle("Body", fontName="Helvetica", fontSize=9.7, textColor=INK, spaceAfter=4, leading=13))

def bullets(items):
    return [Paragraph(f"– {b}", styles["ResumeBullet"]) for b in items]

elements = []

elements.append(Paragraph("Dennis Sanchez", styles["Name"]))
elements.append(Paragraph(
    "dsop079@gmail.com &nbsp;·&nbsp; (848) 299-9642 &nbsp;·&nbsp; "
    "linkedin.com/in/dennis-sanchez-3a2a172a7 &nbsp;·&nbsp; GitHub: DSanchez234 &nbsp;·&nbsp; US Citizen",
    styles["Contact"]))
elements.append(HRFlowable(width="100%", thickness=1, color=BORDER, spaceAfter=4))

elements.append(Paragraph("WORK EXPERIENCE", styles["SectionHead"]))

elements.append(Paragraph("IT Support &amp; Data Operations", styles["JobTitle"]))
elements.append(Paragraph("Jasmine Ice Cream (Family Business) — New Jersey | May 2024 – Present", styles["JobMeta"]))
elements += bullets([
    "Provided front-line technical support for POS systems, 10+ mobile devices (iOS/Android), and truck-mounted equipment, resolving 20+ weekly issues with minimal recurrence.",
    "Managed informal issue tracking using a shared log system; documented 15+ recurring problems with resolution guides to enable faster, consistent troubleshooting.",
    "Managed user device configuration, app setup, and account access for daily business operations.",
    "Built inventory and sales tracking systems in Excel and Python, supporting data-driven purchasing decisions and reducing over-ordering waste.",
])

elements.append(Spacer(1, 6))
elements.append(Paragraph("Computer Science Lab Tutor (Part-Time)", styles["JobTitle"]))
elements.append(Paragraph("Brookdale Community College — Lincroft, NJ | Mar 2024 – Apr 2025", styles["JobMeta"]))
elements += bullets([
    "Provided first-line technical support to 15+ students per session across Python, Java, and C — diagnosing logic errors, environment misconfigurations, and debugging workflow issues.",
    "Guided students through software installation, IDE configuration, and troubleshooting on Windows machines; resolved common access and permission issues.",
    "Delivered Excel training sessions covering data organization, formulas, and analysis functions.",
    "Maintained session records and escalated recurring technical patterns to faculty for further investigation.",
    "Assisted in onboarding new lab users by walking them through environment setup and institutional software access procedures.",
])

elements.append(Spacer(1, 6))
elements.append(Paragraph("Shift Leader", styles["JobTitle"]))
elements.append(Paragraph("Jersey Mike's Subs — Cherry Hill, NJ | Sep 2023 – Aug 2025", styles["JobMeta"]))
elements += bullets([
    "Supervised and coordinated 5–8 team members per shift, maintaining service quality and operational standards under high-volume conditions.",
    "Trained new crew members on procedures and safety protocols; ensured accurate financial recordkeeping including daily deposits and cash reconciliation.",
    "Logged and triaged customer complaints and IT-related issues using an internal ticketing system, escalating unresolved cases to management.",
    "Performed basic register troubleshooting and hardware fixes, coordinating with vendors when issues exceeded first-level resolution.",
])

elements.append(Paragraph("EDUCATION", styles["SectionHead"]))
elements.append(Paragraph("B.S. Computer Science (Transfer)", styles["JobTitle"]))
elements.append(Paragraph("Rutgers University — New Brunswick, NJ | Expected Dec 2027", styles["JobMeta"]))
elements.append(Paragraph("Coursework: Discrete Structures, Intro to Probability, Linear Algebra, System Analysis &amp; Design", styles["Body"]))

elements.append(Spacer(1, 6))
elements.append(Paragraph("A.S. Computer Science", styles["JobTitle"]))
elements.append(Paragraph("Brookdale Community College — Lincroft, NJ | Graduated May 2025", styles["JobMeta"]))
elements.append(Paragraph("GPA: 3.6 | Coursework: Data Structures, Operating Systems, Databases, System Analysis &amp; Design", styles["Body"]))

elements.append(Paragraph("TECHNICAL SKILLS", styles["SectionHead"]))
skills = [
    ("Operating Systems &amp; Hardware", "Windows 10/11, iOS, Android, laptop/desktop setup &amp; reimaging, POS systems, mobile devices"),
    ("Active Directory &amp; Users", "User account management, password resets, permissions"),
    ("Support &amp; Ticketing", "Freshservice, remote desktop tools (AnyDesk, TeamViewer), asset tracking, Google Workspace, Microsoft 365"),
    ("Languages &amp; Analysis", "Python (Pandas, NumPy, Scikit-learn), R, SQL, MySQL"),
    ("Data &amp; Visualization", "Power BI, Excel (Advanced), Plotly, Matplotlib"),
    ("Other", "Git, Jupyter, Statistical Modeling"),
]
for label, val in skills:
    elements.append(Paragraph(f"<b>{label}:</b> {val}", styles["Body"]))

elements.append(Paragraph("ADDITIONAL", styles["SectionHead"]))
elements.append(Paragraph(
    "New Jersey State Seal of Biliteracy (English &amp; Spanish) &nbsp;·&nbsp; "
    "Available for full-time or part-time", styles["Body"]))

doc = SimpleDocTemplate("assets/Dennis_Sanchez_Resume.pdf", pagesize=letter,
                         topMargin=0.55*inch, bottomMargin=0.55*inch,
                         leftMargin=0.65*inch, rightMargin=0.65*inch)
doc.build(elements)
print("Resume PDF generated.")
