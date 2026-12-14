from pathlib import Path
import html
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.fonts import addMapping
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    CondPageBreak,
    LongTable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "output/microsoft-fy2026-research-report.md"
TARGET = ROOT / "output/microsoft-fy2026-research-report.pdf"
BLUE = colors.HexColor("#203E70")
RULE = colors.HexColor("#B9C8DF")
PALE = colors.HexColor("#EDF2F8")
TEXT = colors.HexColor("#202733")
MUTED = colors.HexColor("#566274")
PAGE_WIDTH, PAGE_HEIGHT = A4
CONTENT_WIDTH = PAGE_WIDTH - 30 * mm


def register_fonts():
    fonts = Path("C:/Windows/Fonts")
    for name, filename in (
        ("MemoSans", "arial.ttf"),
        ("MemoSans-Bold", "arialbd.ttf"),
        ("MemoSans-Italic", "ariali.ttf"),
        ("MemoSans-BoldItalic", "arialbi.ttf"),
        ("MemoMono", "cour.ttf"),
    ):
        pdfmetrics.registerFont(TTFont(name, str(fonts / filename)))
    addMapping("MemoSans", 0, 0, "MemoSans")
    addMapping("MemoSans", 1, 0, "MemoSans-Bold")
    addMapping("MemoSans", 0, 1, "MemoSans-Italic")
    addMapping("MemoSans", 1, 1, "MemoSans-BoldItalic")


def inline(text):
    value = html.escape(text.strip(), quote=False)
    value = re.sub(
        r"`([^`]+)`",
        lambda match: f'<font name="MemoMono" size="6.8">{match.group(1)}</font>',
        value,
    )
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    return value


def styles():
    base = getSampleStyleSheet()
    result = {
        "body": ParagraphStyle(
            "MemoBody",
            parent=base["BodyText"],
            fontName="MemoSans",
            fontSize=8.2,
            leading=10.8,
            textColor=TEXT,
            spaceAfter=5,
            splitLongWords=True,
        ),
        "small": ParagraphStyle(
            "MemoSmall",
            parent=base["BodyText"],
            fontName="MemoSans",
            fontSize=6.9,
            leading=8.8,
            textColor=MUTED,
            spaceAfter=3,
            splitLongWords=True,
        ),
        "section": ParagraphStyle(
            "MemoSection",
            parent=base["Heading1"],
            fontName="MemoSans-Bold",
            fontSize=14,
            leading=17,
            textColor=BLUE,
            spaceBefore=9,
            spaceAfter=7,
            keepWithNext=True,
        ),
        "subsection": ParagraphStyle(
            "MemoSubsection",
            parent=base["Heading2"],
            fontName="MemoSans-Bold",
            fontSize=10.5,
            leading=13,
            textColor=BLUE,
            spaceBefore=7,
            spaceAfter=5,
            keepWithNext=True,
        ),
        "bullet": ParagraphStyle(
            "MemoBullet",
            parent=base["BodyText"],
            fontName="MemoSans",
            fontSize=8.1,
            leading=10.6,
            leftIndent=12,
            firstLineIndent=0,
            bulletIndent=1,
            spaceAfter=4,
            splitLongWords=True,
        ),
        "cell": ParagraphStyle(
            "MemoCell",
            parent=base["BodyText"],
            fontName="MemoSans",
            fontSize=6.4,
            leading=7.8,
            textColor=TEXT,
            splitLongWords=True,
        ),
        "header": ParagraphStyle(
            "MemoHeader",
            parent=base["BodyText"],
            fontName="MemoSans-Bold",
            fontSize=6.3,
            leading=7.5,
            textColor=colors.white,
            splitLongWords=True,
        ),
    }
    return result


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.35)
    canvas.line(15 * mm, 12 * mm, PAGE_WIDTH - 15 * mm, 12 * mm)
    canvas.setFont("MemoSans", 6.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(15 * mm, 8 * mm, "ZXY RESEARCH")
    canvas.drawCentredString(PAGE_WIDTH / 2, 8 * mm, f"Page {doc.page}")
    canvas.drawRightString(PAGE_WIDTH - 15 * mm, 8 * mm, "FINANCIAL RESEARCH REPORT")
    canvas.restoreState()


def paragraph(text, style, bullet=None):
    return Paragraph(inline(text), style, bulletText=bullet)


def column_widths(headers, rows):
    count = len(headers)
    width = CONTENT_WIDTH
    normalized = [re.sub(r"[*`]", "", item).strip() for item in headers]
    if count == 7:
        return [128] + [(width - 128) / 6] * 6
    if count == 5 and "Current ratio" in normalized:
        return [58, 82, 85, 195, width - 420]
    if count == 5:
        return [55, 68, 70, 155, width - 348]
    if count == 4 and "Run-relative path" in normalized:
        return [45, 137, 151, width - 333]
    if count == 4 and "document_id" in normalized:
        return [28, 123, 166, width - 317]
    if count == 4 and "Result" in normalized:
        return [100, 105, 205, width - 410]
    if count == 4:
        return [48] + [(width - 48) / 3] * 3
    if count == 3:
        return [100, 155, width - 255]
    if count == 2:
        return [125, width - 125]
    return [width / count] * count


def markdown_table(headers, rows, style):
    data = [[paragraph(item, style["header"]) for item in headers]]
    data.extend([[paragraph(item, style["cell"]) for item in row] for row in rows])
    table = LongTable(
        data,
        colWidths=column_widths(headers, rows),
        repeatRows=1,
        hAlign="LEFT",
        splitByRow=1,
    )
    commands = [
        ("BACKGROUND", (0, 0), (-1, 0), BLUE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.25, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    for index in range(1, len(data)):
        if index % 2 == 0:
            commands.append(("BACKGROUND", (0, index), (-1, index), colors.HexColor("#F6F8FB")))
    table.setStyle(TableStyle(commands))
    return table


def parse_rows(lines, start):
    headers = [item.strip() for item in lines[start].strip().strip("|").split("|")]
    index = start + 2
    rows = []
    while index < len(lines) and lines[index].lstrip().startswith("|"):
        rows.append([item.strip() for item in lines[index].strip().strip("|").split("|")])
        index += 1
    return headers, rows, index


def full_report(style):
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    start = next(index for index, line in enumerate(lines) if line.startswith("## "))
    lines = lines[start:]
    story = []
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        if not line:
            index += 1
            continue
        if line == "---":
            story.append(Spacer(1, 5))
            index += 1
            continue
        if line.startswith("|") and index + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[index + 1].strip()):
            headers, rows, index = parse_rows(lines, index)
            story.append(Spacer(1, 3))
            story.append(markdown_table(headers, rows, style))
            story.append(Spacer(1, 7))
            continue
        if line.startswith("## "):
            if line[3:] == "Post-review delivery addendum":
                story.append(PageBreak())
            else:
                story.append(CondPageBreak(85))
            story.append(paragraph(line[3:], style["section"]))
        elif line.startswith("### "):
            story.append(CondPageBreak(55))
            story.append(paragraph(line[4:], style["subsection"]))
        elif line.startswith("- "):
            story.append(paragraph(line[2:], style["bullet"], bullet="•"))
        elif re.match(r"^\d+\.\s+", line):
            match = re.match(r"^(\d+)\.\s+(.*)$", line)
            story.append(paragraph(match.group(2), style["bullet"], bullet=f"{match.group(1)}."))
        else:
            story.append(paragraph(line, style["body"]))
        index += 1
    return story


def cover(style):
    title_style = ParagraphStyle(
        "CoverTitle",
        parent=style["section"],
        fontSize=19,
        leading=22,
        spaceAfter=5,
    )
    type_style = ParagraphStyle(
        "CoverType",
        parent=style["small"],
        fontName="MemoSans-Bold",
        fontSize=8.5,
        leading=10,
        textColor=BLUE,
    )
    team_style = ParagraphStyle(
        "CoverTeam",
        parent=style["body"],
        fontName="MemoSans-Bold",
        fontSize=10,
        leading=12,
        alignment=TA_RIGHT,
        textColor=colors.white,
    )
    finding_style = ParagraphStyle(
        "CoverFinding",
        parent=style["body"],
        fontName="MemoSans-Bold",
        fontSize=10.5,
        leading=14,
        textColor=BLUE,
        spaceAfter=0,
    )
    cover_head = ParagraphStyle(
        "CoverHead",
        parent=style["body"],
        fontName="MemoSans-Bold",
        fontSize=8.2,
        leading=10,
        textColor=BLUE,
        spaceBefore=3,
        spaceAfter=2,
    )
    cover_body = ParagraphStyle(
        "CoverBody",
        parent=style["body"],
        fontSize=7.2,
        leading=9.2,
        spaceAfter=4,
    )
    left = [
        Paragraph("14 December 2026", style["small"]),
        Spacer(1, 5),
        Paragraph("FINANCIAL RESEARCH REPORT", type_style),
        Paragraph("Microsoft Corporation (NASDAQ: MSFT)", title_style),
        paragraph("FY2024–FY2026 ended June 30; Q1 FY2027 ended 2026-09-30", style["small"]),
        paragraph("USD millions except per-share amounts, ratios, and identified share counts", style["small"]),
    ]
    right = [
        Paragraph("ZXY RESEARCH", team_style),
        Spacer(1, 8),
        Paragraph("Equity and financial analysis", ParagraphStyle("Desk", parent=style["small"], alignment=TA_RIGHT)),
    ]
    title_table = Table([[left, right]], colWidths=[CONTENT_WIDTH - 145, 145])
    title_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (1, 0), (1, 0), BLUE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 0), (-1, -1), 0.7, BLUE),
    ]))
    finding = Table(
        [[Paragraph(
            "Positive historical financial conclusion, qualified by declining free cash flow, rising capital intensity, and execution risk; valuation evidence is insufficient for a target price.",
            finding_style,
        )]],
        colWidths=[CONTENT_WIDTH],
    )
    finding.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PALE),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    narrative = [
        Paragraph("Scope", cover_head),
        paragraph("Frozen six-source public snapshot covering FY2024–FY2026 and unaudited Q1 FY2027 versus Q1 FY2026. Annual former-segment and Q1 recast-segment presentations remain separate.", cover_body),
        Paragraph("Findings", cover_head),
        paragraph("Revenue increased from USD 245,122m in FY2024 to 331,839m in FY2026; Q1 FY2027 revenue was 92,279m. Derived FY2026 revenue growth was 17.79% and operating margin was 46.78%. CFO exceeded net income in every measured period.", cover_body),
        Paragraph("Interpretation", cover_head),
        paragraph("Derived FCF declined from USD 74,071m in FY2024 to 66,987m in FY2026 as cash capex rose to 115,948m. Q1 FY2027 FCF was 18,633m versus 25,663m. Azure and Copilot disclosures support commercialization, but no AI-only ROI is established.", cover_body),
        Paragraph("Risks and limitations", cover_head),
        paragraph("AI returns, infrastructure capacity and power, competition, cybersecurity, regulation, litigation, tax, and macro conditions are material. Comparable-company valuation and DCF lack required peer, consensus, forecast, WACC, and consistently dated share-count inputs.", cover_body),
    ]
    key_rows = [
        ["USD millions", "FY2024", "FY2025", "FY2026"],
        ["Revenue", "245,122", "281,724", "331,839"],
        ["Operating income", "109,433", "128,528", "155,237"],
        ["Net income", "88,136", "101,832", "133,749"],
        ["CFO", "118,548", "136,162", "182,935"],
        ["Cash capex", "-44,477", "-64,551", "-115,948"],
        ["FCF (derived)", "74,071", "71,611", "66,987"],
    ]
    key_data = [[paragraph(value, style["header"] if row == 0 else style["cell"]) for value in values] for row, values in enumerate(key_rows)]
    key_table = Table(key_data, colWidths=[62, 43, 43, 43], repeatRows=1)
    key_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLUE),
        ("GRID", (0, 0), (-1, -1), 0.25, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    sidebar = [
        Paragraph("Key financial data", cover_head),
        key_table,
        Spacer(1, 4),
        paragraph("FCF is analyst-defined CFO plus cash-flow-statement additions to property and equipment, retained as a negative outflow. Source: FY2026 10-K, Part II, Item 8; FIN-CALC-020–022.", style["small"]),
        Paragraph("Valuation context", cover_head),
        paragraph("MSFT unadjusted close: USD 439.91 on 2026-12-11. Peer multiples, consensus, complete DCF inputs, and exact market-date shares are unavailable; no target price is supported.", cover_body),
    ]
    columns = Table([[narrative, sidebar]], colWidths=[CONTENT_WIDTH - 201, 201])
    columns.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("RIGHTPADDING", (0, 0), (0, 0), 10),
        ("LEFTPADDING", (1, 0), (1, 0), 0),
        ("RIGHTPADDING", (1, 0), (1, 0), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    notes = [
        [Paragraph("PREPARED BY", cover_head), Paragraph("SOURCES AND DATES", cover_head)],
        [paragraph("ZXY Research Orchestrator<br/>Coverage: business, financials, Azure/AI, risks, and valuation evidence", style["small"]), paragraph("Frozen retrieval through 2026-12-14T03:05:08Z; market data 2026-12-11. Microsoft FY2026 10-K, Q1 FY2027 10-Q and earnings release, SEC Companyfacts, Nasdaq, and U.S. Treasury. Exact identities and locators appear in the appendix.", style["small"])],
        [Paragraph("CHECKS", cover_head), Paragraph("PREPARATION", cover_head)],
        [paragraph("All 36 calculations reproduced. Two independent clean Critic Lead rounds cover identical candidate/evidence. Recalculations: 7/8 across 6/7 ratio formulas; zero mismatches. Package verification and human approval remain separate at preparation.", style["small"]), paragraph("ZXY 0.1.6 Controller, native specialist analysis and independent review, runtime Decimal calculations. PDF generated from the reviewed Markdown plus a post-review addendum.", style["small"])],
    ]
    notes_table = Table(notes, colWidths=[CONTENT_WIDTH * 0.36, CONTENT_WIDTH * 0.64])
    notes_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEABOVE", (0, 0), (-1, 0), 0.5, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return [title_table, Spacer(1, 10), finding, Spacer(1, 10), columns, Spacer(1, 8), notes_table, PageBreak()]


def main():
    register_fonts()
    style = styles()
    document = SimpleDocTemplate(
        str(TARGET),
        pagesize=A4,
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=12 * mm,
        bottomMargin=17 * mm,
        title="Microsoft Corporation FY2026 and Q1 FY2027 financial research",
        author="ZXY Research",
        subject="Source-backed financial research with two clean consolidated reviews",
    )
    story = cover(style)
    story.extend(full_report(style))
    document.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"Built {TARGET}")


if __name__ == "__main__":
    main()
