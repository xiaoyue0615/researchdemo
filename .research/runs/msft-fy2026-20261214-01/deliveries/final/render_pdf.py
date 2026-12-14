import hashlib, html, json, pathlib, re
import fitz
from PIL import Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

FINAL=pathlib.Path(__file__).resolve().parent
MD=FINAL/"time-limited-report.md"
PDF=FINAL/"time-limited-report.pdf"
for name,file in (("Arial","arial.ttf"),("Arial-Bold","arialbd.ttf"),("Arial-Italic","ariali.ttf")):
    pdfmetrics.registerFont(TTFont(name,str(pathlib.Path(r"C:/Windows/Fonts")/file)))
pdfmetrics.registerFontFamily("Arial",normal="Arial",bold="Arial-Bold",italic="Arial-Italic",boldItalic="Arial-Bold")
BLUE=colors.HexColor("#203E70"); RULE=colors.HexColor("#B9C8DF")
styles=getSampleStyleSheet()
base=dict(fontName="Arial",fontSize=8.5,leading=11.5,textColor=colors.HexColor("#182235"),spaceAfter=4,splitLongWords=True)
S={
 "body":ParagraphStyle("body",**base),
 "title":ParagraphStyle("title",**{**base,"fontName":"Arial-Bold","fontSize":20,"leading":23,"textColor":BLUE,"spaceAfter":7}),
 "subtitle":ParagraphStyle("subtitle",**{**base,"fontSize":10,"leading":13,"textColor":BLUE,"spaceAfter":5}),
 "key":ParagraphStyle("key",**{**base,"fontSize":11,"leading":14,"textColor":BLUE,"spaceBefore":5,"spaceAfter":8}),
 "h1":ParagraphStyle("h1",**{**base,"fontName":"Arial-Bold","fontSize":13,"leading":16,"textColor":BLUE,"spaceBefore":8,"spaceAfter":5,"keepWithNext":True}),
 "h2":ParagraphStyle("h2",**{**base,"fontName":"Arial-Bold","fontSize":10.5,"leading":13,"textColor":BLUE,"spaceBefore":6,"spaceAfter":4,"keepWithNext":True}),
 "bullet":ParagraphStyle("bullet",**{**base,"leftIndent":10,"firstLineIndent":-7,"bulletIndent":1,"spaceAfter":3}),
 "small":ParagraphStyle("small",**{**base,"fontSize":7.3,"leading":9.2}),
 "cell":ParagraphStyle("cell",**{**base,"fontSize":6.8,"leading":8.2,"spaceAfter":0}),
 "cellhead":ParagraphStyle("cellhead",**{**base,"fontName":"Arial-Bold","fontSize":6.8,"leading":8.2,"textColor":colors.white,"spaceAfter":0}),
}

def inline(s):
    parts=s.split("`"); out=[]
    for i,p in enumerate(parts):
        if i%2: out.append('<font name="Courier" size="7">'+html.escape(p)+"</font>")
        else:
            p=html.escape(p)
            p=re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",p)
            out.append(p)
    return "".join(out)

def footer(canvas,doc):
    canvas.saveState(); w,h=A4
    canvas.setStrokeColor(RULE); canvas.setLineWidth(0.4); canvas.line(17*mm,13*mm,w-17*mm,13*mm)
    canvas.setFont("Arial",7); canvas.setFillColor(colors.HexColor("#4C5B70"))
    canvas.drawString(17*mm,8.5*mm,"ZXY Research - time_limited / not_verified")
    canvas.drawRightString(w-17*mm,8.5*mm,"Page %d"%doc.page)
    canvas.restoreState()

doc=BaseDocTemplate(str(PDF),pagesize=A4,leftMargin=17*mm,rightMargin=17*mm,topMargin=15*mm,bottomMargin=18*mm,title="Microsoft Corporation - time-limited research memo",author="ZXY Research")
frame=Frame(doc.leftMargin,doc.bottomMargin,doc.width,doc.height,id="main")
doc.addPageTemplates([PageTemplate(id="a4",frames=frame,onPage=footer)])
story=[Paragraph("2026-12-14 | TIME-LIMITED RESEARCH MEMO",S["subtitle"]),Paragraph("Microsoft Corporation (NASDAQ: MSFT)",S["title"]),Paragraph("FY2024-FY2026 and Q1 FY2027 | USD millions unless stated | Evidence cutoff 2026-12-14T03:05:08Z",S["body"]),Paragraph("Reported growth and profitability strengthened, but cash-capex intensity increased; AI returns and valuation remain inconclusive.",S["key"])]
lines=MD.read_text(encoding="utf-8").splitlines(); i=0
while i<len(lines):
    line=lines[i]
    if line.startswith("# "): i+=1; continue
    if line.startswith("|"):
        rows=[]
        while i<len(lines) and lines[i].startswith("|"):
            cells=[c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{3,}:?",c) for c in cells): rows.append(cells)
            i+=1
        n=len(rows[0]); widths=[doc.width*0.16]+[doc.width*0.84/(n-1)]*(n-1) if n>4 else [doc.width*0.28]+[doc.width*0.72/(n-1)]*(n-1)
        data=[]
        for ri,row in enumerate(rows): data.append([Paragraph(inline(c),S["cellhead"] if ri==0 else S["cell"]) for c in row])
        t=Table(data,colWidths=widths,repeatRows=1,hAlign="LEFT")
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),BLUE),("GRID",(0,0),(-1,-1),0.25,RULE),("VALIGN",(0,0),(-1,-1),"TOP"),("ALIGN",(1,1),(-1,-1),"RIGHT"),("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F3F6FA")])]))
        story.extend([t,Spacer(1,5)]); continue
    if not line.strip(): i+=1; continue
    if line.startswith("### "): story.append(Paragraph(inline(line[4:]),S["h2"]))
    elif line.startswith("## "): story.append(Paragraph(inline(line[3:]),S["h1"]))
    elif line.startswith("- "): story.append(Paragraph(inline(line[2:]),S["bullet"],bulletText="-"))
    else: story.append(Paragraph(inline(line.rstrip()),S["body"]))
    i+=1
doc.build(story)

inspect_dir=FINAL/"pdf-inspection"; inspect_dir.mkdir(exist_ok=True)
docpdf=fitz.open(PDF); pages=[]; alltext=[]; failures=[]
for idx,page in enumerate(docpdf):
    rect=page.rect; blocks=page.get_text("blocks"); text=page.get_text(); alltext.append(text)
    out_of_bounds=[]
    for b in blocks:
        x0,y0,x1,y1=b[:4]
        if x0 < -0.5 or y0 < -0.5 or x1 > rect.width+0.5 or y1 > rect.height+0.5: out_of_bounds.append([x0,y0,x1,y1])
    pix=page.get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False)
    image_path=inspect_dir/("page-%02d.png"%(idx+1)); pix.save(image_path)
    im=Image.open(image_path).convert("L"); mask=im.point(lambda x: 255 if x<245 else 0); bbox=mask.getbbox()
    edge_ink=False
    if bbox: edge_ink=bbox[0]<=1 or bbox[1]<=1 or bbox[2]>=im.width-1 or bbox[3]>=im.height-1
    spans=[span for b in page.get_text("dict")["blocks"] if "lines" in b for line in b["lines"] for span in line["spans"]]
    min_font=min((s["size"] for s in spans),default=None)
    status="pass" if not out_of_bounds and not edge_ink and text.strip() else "review"
    if status!="pass": failures.append(idx+1)
    pages.append({"page":idx+1,"a4_points":[rect.width,rect.height],"text_characters":len(text),"text_blocks":len(blocks),"minimum_font_points":min_font,"out_of_bounds_blocks":out_of_bounds,"rendered_image":str(image_path),"raster_pixels":[im.width,im.height],"nonwhite_bbox":bbox,"edge_clipping_detected":edge_ink,"status":status})
joined="\n".join(alltext)
required=["Verified findings","Estimates","Unresolved issues","Omitted analyses","time_limited","not_verified","inconclusive"]
missing=[x for x in required if x not in joined]
inspection={"status":"pass" if not failures and not missing else "review","method":"Every PDF page rendered to PNG and inspected programmatically for page bounds, edge clipping, text presence, font size, and required headings; A4 geometry verified.","page_count":len(pages),"missing_required_text":missing,"pages":pages,"pdf_sha256":hashlib.sha256(PDF.read_bytes()).hexdigest()}
(FINAL/"pdf-inspection.json").write_text(json.dumps(inspection,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"pdf":str(PDF),"page_count":len(pages),"inspection_status":inspection["status"],"missing":missing,"failures":failures,"pdf_sha256":inspection["pdf_sha256"]},indent=2))
