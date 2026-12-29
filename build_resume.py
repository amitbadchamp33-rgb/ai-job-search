#!/usr/bin/env python3
"""Generate a Customer Service Representative-tailored resume for Amit Sethi."""

# ----------------------------------------------------------------------------
# Shared content (single source of truth for PDF + DOCX)
# ----------------------------------------------------------------------------

NAME = "Amit Sethi"
TARGET = "Customer Support & Service Professional"
CONTACT = ("amitsethi.work@yahoo.com  |  +91 78730 20706  |  India 751019  |  "
           "Available U.S. business hours (PT / CT / ET)")

SUMMARY = (
    "Customer-focused professional with 5+ years of fully remote experience "
    "resolving customer disputes and partnering with Support, Finance, and "
    "Operations teams at a merchant dispute-management platform. Combines strong "
    "written communication, CRM and ticketing-system fluency, and the ability to "
    "manage 150-250 cases per day with accuracy and a service-first mindset. "
    "Fully fluent in English, self-directed, and comfortable working independently "
    "across U.S. time zones. Eager to build a long-term customer service career "
    "with a people-first company."
)

CORE_SKILLS = [
    "Customer communication & written correspondence",
    "CRM & support ticketing systems",
    "High-volume case management & prioritization",
    "Accurate data entry & record-keeping",
    "Cross-functional collaboration (Support, Finance, Ops)",
    "Problem resolution & escalation",
    "Documentation & status reporting",
    "Attention to detail & deadline management",
    "Microsoft Excel / Google Sheets",
    "Google Workspace (Docs, Sheets, Gmail)",
    "Remote work & self-management",
    "Proactive customer follow-up",
]

EXPERIENCE = [
    {
        "role": "Chargeback Specialist - Dispute Resolution / Customer Support",
        "company": "ChargebackHelp",
        "dates": "Dec 2021 - Oct 2026",
        "bullets": [
            "Resolved customer (merchant) disputes end-to-end - from first notification to "
            "final disposition - with a customer-first mindset, protecting client "
            "relationships while recovering revenue.",
            "Reviewed customer communication histories, transaction data, and account "
            "activity to determine issue validity and deliver accurate, well-documented "
            "resolutions.",
            "Partnered daily with Customer Support, Finance, and Payments Operations to "
            "resolve cross-functional issues and improve the customer experience.",
            "Advised Support and Operations on fulfillment communication, billing "
            "descriptors, and process gaps to prevent recurring issues and improve "
            "satisfaction.",
            "Managed 150-250 cases per day in ticketing and card-network portals, "
            "prioritizing urgent items and meeting strict deadlines with consistent accuracy.",
            "Maintained detailed, accurate case records and produced clear status and "
            "outcome reports for merchant and internal stakeholders.",
            "Identified patterns and escalated qualified issues to Fraud and Payments "
            "teams, showing proactive problem-solving.",
            "Worked fully remote and independently for nearly 5 years, communicating "
            "clearly across U.S. business hours.",
        ],
    },
    {
        "role": "Freelance Product Design & Manufacturing Consultant",
        "company": "Self-Employed",
        "dates": "Jan 2019 - Jan 2021",
        "bullets": [
            "Served as the primary point of contact for clients, managing relationships "
            "and expectations independently.",
            "Translated client needs into actionable recommendations and delivered "
            "projects on time and to specification.",
            "Recommended process and material improvements that increased productivity "
            "and reduced costs.",
            "Built trust through clear, proactive communication and reliable follow-through.",
        ],
    },
    {
        "role": "Art Director / Project Manager",
        "company": "Esthete Design Studio",
        "dates": "Jan 2018 - Jan 2020",
        "bullets": [
            "Aligned visual concepts with client briefs and brand strategy to ensure "
            "client satisfaction.",
            "Collaborated with designers, copywriters, and photographers to deliver "
            "cohesive brand stories.",
            "Reviewed deliverables for quality and consistency across print and digital "
            "channels.",
        ],
    },
]

EDUCATION = [
    ("BA, Product Design", "National Institute of Fashion Technology, India  |  2017"),
    ("Higher Secondary (12th), Computer Science", "DAV Public School  |  2013"),
]

FOOTER_NOTES = [
    "Fully fluent in English",
    "Available U.S. business hours (PT / CT / ET), fully remote",
    "Long-term, full-time commitment",
    "Comfortable with CRM, ticketing systems, Google Workspace & remote collaboration tools",
]


# ----------------------------------------------------------------------------
# PDF generation (reportlab)
# ----------------------------------------------------------------------------

def build_pdf(path):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT
    from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                    TableStyle, ListFlowable, ListItem, HRFlowable)

    NAVY = colors.HexColor("#1F3A5F")
    GREY = colors.HexColor("#555555")
    LIGHT = colors.HexColor("#EEF2F7")

    styles = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=styles["Normal"], fontName="Helvetica",
                          fontSize=9.5, leading=12, textColor=colors.black)
    name_st = ParagraphStyle("name", parent=styles["Normal"], fontName="Helvetica-Bold",
                             fontSize=22, leading=24, textColor=NAVY, spaceAfter=1)
    target_st = ParagraphStyle("target", parent=styles["Normal"], fontName="Helvetica-Oblique",
                               fontSize=11, leading=14, textColor=GREY, spaceAfter=2)
    contact_st = ParagraphStyle("contact", parent=styles["Normal"], fontName="Helvetica",
                                fontSize=8.5, leading=11, textColor=GREY)
    h2 = ParagraphStyle("h2", parent=styles["Normal"], fontName="Helvetica-Bold",
                        fontSize=11.5, leading=14, textColor=NAVY, spaceBefore=4, spaceAfter=2)
    bullet = ParagraphStyle("bullet", parent=body, leftIndent=10, bulletIndent=0, spaceAfter=1.3)
    role_st = ParagraphStyle("role", parent=styles["Normal"], fontName="Helvetica-Bold",
                             fontSize=10, leading=12.5, textColor=colors.black)
    comp_st = ParagraphStyle("comp", parent=styles["Normal"], fontName="Helvetica",
                             fontSize=9.5, leading=12, textColor=GREY)
    edu_t = ParagraphStyle("edu_t", parent=styles["Normal"], fontName="Helvetica-Bold",
                           fontSize=9.5, leading=12, textColor=colors.black)
    edu_s = ParagraphStyle("edu_s", parent=styles["Normal"], fontName="Helvetica",
                           fontSize=9, leading=12, textColor=GREY)

    doc = SimpleDocTemplate(path, pagesize=A4,
                            leftMargin=16 * mm, rightMargin=16 * mm,
                            topMargin=11 * mm, bottomMargin=10 * mm,
                            title="Amit Sethi - Customer Service Resume")

    el = []
    el.append(Paragraph(NAME, name_st))
    el.append(Paragraph(TARGET, target_st))
    el.append(Paragraph(CONTACT, contact_st))
    el.append(Spacer(1, 3))
    el.append(HRFlowable(width="100%", thickness=1.2, color=NAVY))
    el.append(Spacer(1, 4))

    el.append(Paragraph("Summary", h2))
    el.append(Paragraph(SUMMARY, body))
    el.append(Spacer(1, 2))

    el.append(Paragraph("Core Skills", h2))
    # two-column skill table
    half = (len(CORE_SKILLS) + 1) // 2
    left = CORE_SKILLS[:half]
    right = CORE_SKILLS[half:]
    rows = []
    for i in range(half):
        l = left[i]
        r = right[i] if i < len(right) else ""
        rows.append([Paragraph("&bull; " + l, body),
                     Paragraph("&bull; " + r, body) if r else Paragraph("", body)])
    skill_tbl = Table(rows, colWidths=[88 * mm, 88 * mm])
    skill_tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 0.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0.5),
    ]))
    el.append(skill_tbl)
    el.append(Spacer(1, 2))

    el.append(Paragraph("Experience", h2))
    for job in EXPERIENCE:
        hdr = Table(
            [[Paragraph(job["role"], role_st), Paragraph(job["dates"], comp_st)]],
            colWidths=[120 * mm, 56 * mm])
        hdr.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 1),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ("ALIGN", (1, 0), (1, 0), "RIGHT"),
        ]))
        el.append(hdr)
        el.append(Paragraph(job["company"], comp_st))
        el.append(Spacer(1, 1.5))
        items = [ListItem(Paragraph(b, bullet), leftIndent=10, value="\u2022") for b in job["bullets"]]
        el.append(ListFlowable(items, bulletType="bullet", start="\u2022",
                               leftIndent=10, bulletFontSize=8, spaceBefore=0, spaceAfter=0))
        el.append(Spacer(1, 2))

    el.append(Paragraph("Education", h2))
    for title, sub in EDUCATION:
        e = Table([[Paragraph(title, edu_t), Paragraph(sub, edu_s)]],
                  colWidths=[70 * mm, 106 * mm])
        e.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("ALIGN", (1, 0), (1, 0), "RIGHT"),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ]))
        el.append(e)

    el.append(Paragraph("Availability & What I Bring", h2))
    notes = [ListItem(Paragraph(n, bullet), leftIndent=10, value="\u2022") for n in FOOTER_NOTES]
    el.append(ListFlowable(notes, bulletType="bullet", start="\u2022",
                           leftIndent=10, bulletFontSize=8, spaceBefore=0, spaceAfter=0))

    doc.build(el)
    print("PDF written:", path)


# ----------------------------------------------------------------------------
# DOCX generation (python-docx)
# ----------------------------------------------------------------------------

def build_docx(path):
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    NAVY = RGBColor(0x1F, 0x3A, 0x5F)
    GREY = RGBColor(0x55, 0x55, 0x55)

    doc = Document()
    # narrow margins
    for s in doc.sections:
        s.top_margin = Inches(0.55)
        s.bottom_margin = Inches(0.5)
        s.left_margin = Inches(0.65)
        s.right_margin = Inches(0.65)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10)

    def shade(par, hexcolor):
        pPr = par._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), hexcolor)
        pPr.append(shd)

    # Header
    p = doc.add_paragraph()
    r = p.add_run(NAME)
    r.bold = True
    r.font.size = Pt(22)
    r.font.color.rgb = NAVY
    p.space_after = Pt(0)

    p = doc.add_paragraph()
    r = p.add_run(TARGET)
    r.italic = True
    r.font.size = Pt(11)
    r.font.color.rgb = GREY
    p.space_after = Pt(0)

    p = doc.add_paragraph()
    r = p.add_run(CONTACT)
    r.font.size = Pt(8.5)
    r.font.color.rgb = GREY
    p.space_after = Pt(4)

    # rule
    hr = doc.add_paragraph()
    pPr = hr._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1F3A5F")
    pbdr.append(bottom)
    pPr.append(pbdr)
    hr.space_after = Pt(4)

    def heading(text):
        pp = doc.add_paragraph()
        pp.space_before = Pt(6)
        pp.space_after = Pt(2)
        rr = pp.add_run(text)
        rr.bold = True
        rr.font.size = Pt(11.5)
        rr.font.color.rgb = NAVY
        return pp

    heading("Summary")
    doc.add_paragraph(SUMMARY).space_after = Pt(2)

    heading("Core Skills")
    half = (len(CORE_SKILLS) + 1) // 2
    left = CORE_SKILLS[:half]
    right = CORE_SKILLS[half:]
    tbl = doc.add_table(rows=half, cols=2)
    tbl.autofit = True
    for i in range(half):
        c0 = tbl.cell(i, 0)
        c0.text = "\u2022 " + left[i]
        c0.paragraphs[0].runs[0].font.size = Pt(10)
        c1 = tbl.cell(i, 1)
        c1.text = ("\u2022 " + right[i]) if i < len(right) else ""
        for run in c1.paragraphs[0].runs:
            run.font.size = Pt(10)
    # remove table borders
    tbl_pr = tbl._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "none")
        borders.append(e)
    tbl_pr.append(borders)

    heading("Experience")
    for job in EXPERIENCE:
        pp = doc.add_paragraph()
        pp.space_after = Pt(0)
        rr = pp.add_run(job["role"])
        rr.bold = True
        rr.font.size = Pt(10.5)
        rr2 = pp.add_run("   " + job["dates"])
        rr2.font.size = Pt(9.5)
        rr2.font.color.rgb = GREY
        pc = doc.add_paragraph()
        pc.space_after = Pt(1)
        rc = pc.add_run(job["company"])
        rc.font.size = Pt(9.5)
        rc.font.color.rgb = GREY
        for b in job["bullets"]:
            pb = doc.add_paragraph(style="List Bullet")
            pb.add_run(b).font.size = Pt(10)
            pb.space_after = Pt(1)

    heading("Education")
    for title, sub in EDUCATION:
        pp = doc.add_paragraph()
        pp.space_after = Pt(1)
        rt = pp.add_run(title + "    ")
        rt.bold = True
        rt.font.size = Pt(10)
        rs = pp.add_run(sub)
        rs.font.size = Pt(9.5)
        rs.font.color.rgb = GREY

    heading("Availability & What I Bring")
    for n in FOOTER_NOTES:
        pb = doc.add_paragraph(style="List Bullet")
        pb.add_run(n).font.size = Pt(10)
        pb.space_after = Pt(1)

    doc.save(path)
    print("DOCX written:", path)


if __name__ == "__main__":
    build_pdf("/home/user/ai-job-search/Amit_Sethi_Resume_Customer_Service.pdf")
    build_docx("/home/user/ai-job-search/Amit_Sethi_Resume_Customer_Service.docx")
