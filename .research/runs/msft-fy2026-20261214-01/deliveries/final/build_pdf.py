import hashlib, json, pathlib, re, shutil, subprocess

FINAL=pathlib.Path(__file__).resolve().parent
MD=FINAL/"time-limited-report.md"
REPORT=FINAL/"report"
SECTIONS=REPORT/"sections"
TABLES=FINAL/"output/tables"
SECTIONS.mkdir(parents=True,exist_ok=True); TABLES.mkdir(parents=True,exist_ok=True)
INDEX=FINAL/"calculations/index.json"
first_request=json.loads((FINAL/"calculations/requests/revenue-growth-fy2025.json").read_text(encoding="utf-8"))
code_sha=first_request["calculation"]["code_sha256"]
text=MD.read_text(encoding="utf-8")
text=re.sub(r"Every result has .*?The per-file request/result paths", "Every result has `evidence_label: deterministic`, formula/version, decimal inputs, exact source figures and locators, full-precision result, code identity `calculations.py`, and executed runtime code SHA-256 `"+code_sha+"`. The per-file request/result paths", text, flags=re.S)
text=text.replace("Normalized table data: `deliveries/final/normalized-financial-data.csv`.", "Calculation index: `deliveries/final/calculations/index.json`; SHA-256 `"+hashlib.sha256(INDEX.read_bytes()).hexdigest()+"`.\n\nNormalized table data: `deliveries/final/normalized-financial-data.csv`; SHA-256 `"+hashlib.sha256((FINAL/"normalized-financial-data.csv").read_bytes()).hexdigest()+"`.")
MD.write_text(text,encoding="utf-8")

def esc(s):
    parts=s.split("`")
    out=[]
    for i,part in enumerate(parts):
        if i%2:
            out.append(r"\path{"+part+"}")
        else:
            part=part.replace("\\",r"\textbackslash{}").replace("&",r"\&").replace("%",r"\%").replace("$",r"\$").replace("#",r"\#").replace("_",r"\_")
            part=part.replace("×",r"$\times$")
            part=re.sub(r"\*\*(.+?)\*\*",r"\\textbf{\1}",part)
            out.append(part)
    return "".join(out)

lines=text.splitlines()
body=[]; i=0; table_no=0; in_list=False
while i<len(lines):
    line=lines[i]
    if line.startswith("# "):
        i+=1; continue
    if line.startswith("|"):
        if in_list: body.append(r"\end{itemize}"); in_list=False
        rows=[]
        while i<len(lines) and lines[i].startswith("|"):
            cells=[c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{3,}:?",c) for c in cells): rows.append(cells)
            i+=1
        table_no+=1
        cols=len(rows[0]); align="@{}l"+"r"*(cols-1)+"@{}"
        content=[r"\begin{tabular}{"+align+"}",r"\toprule"]
        for ri,row in enumerate(rows):
            content.append(" & ".join(esc(c) for c in row)+r" \\")
            if ri==0: content.append(r"\midrule")
        content += [r"\bottomrule",r"\end{tabular}"]
        (TABLES/("table-%02d.tex"%table_no)).write_text("\n".join(content)+"\n",encoding="utf-8")
        body += [r"\begin{center}\footnotesize\setlength{\tabcolsep}{3pt}",r"\input{../output/tables/table-%02d.tex}"%table_no,r"\end{center}"]
        continue
    if not line.strip():
        if in_list: body.append(r"\end{itemize}"); in_list=False
        i+=1; continue
    if line.startswith("### "):
        if in_list: body.append(r"\end{itemize}"); in_list=False
        body.append(r"\subsection*{"+esc(line[4:])+"}")
    elif line.startswith("## "):
        if in_list: body.append(r"\end{itemize}"); in_list=False
        body.append(r"\section*{"+esc(line[3:])+"}")
    elif line.startswith("- "):
        if not in_list: body.append(r"\begin{itemize}"); in_list=True
        body.append(r"\item "+esc(line[2:]))
    else:
        if in_list: body.append(r"\end{itemize}"); in_list=False
        body.append(esc(line.rstrip())+r"\par")
    i+=1
if in_list: body.append(r"\end{itemize}")
(SECTIONS/"content.tex").write_text("\n".join(body)+"\n",encoding="utf-8")

main=r"""\documentclass[a4paper,10pt]{article}
\usepackage[margin=17mm,footskip=9mm]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[scaled=0.96]{helvet}
\renewcommand{\familydefault}{\sfdefault}
\usepackage{textcomp,booktabs,graphicx,xcolor,caption,xurl,fancyhdr,array}
\definecolor{MemoBlue}{HTML}{203E70}
\definecolor{MemoRule}{HTML}{B9C8DF}
\usepackage[colorlinks=true,linkcolor=MemoBlue,urlcolor=MemoBlue]{hyperref}
\captionsetup{font=small,labelfont=bf,skip=4pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\setlength{\emergencystretch}{2em}
\sloppy
\newcommand{\ReportTitle}{Microsoft Corporation (NASDAQ: MSFT)}
\newcommand{\ReportType}{TIME-LIMITED RESEARCH MEMO}
\newcommand{\ReportDate}{2026-12-14}
\newcommand{\DataDate}{2026-12-14T03:05:08Z}
\newcommand{\ReportScope}{FY2024--FY2026 and Q1 FY2027; USD millions unless stated}
\newcommand{\TeamName}{ZXY Research}
\newcommand{\DeskName}{Financial research}
\newcommand{\KeyFinding}{Reported growth and profitability strengthened, but cash-capex intensity increased; AI returns and valuation remain inconclusive.}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0.3pt}
\fancyfoot[L]{\scriptsize\TeamName\ --- time\_limited / not\_verified}
\fancyfoot[R]{\scriptsize Page \thepage}
\begin{document}
\begin{minipage}[t]{0.72\textwidth}
\vspace{0pt}{\small\ReportDate}\par\medskip
{\color{MemoBlue}\hrule height 0.5pt}\smallskip
{\large\ReportType}\par
{\LARGE\bfseries\ReportTitle}\par\medskip
\ReportScope
\end{minipage}\hfill
\begin{minipage}[t]{0.22\textwidth}
\vspace{0pt}\raggedleft
\colorbox{MemoBlue}{\parbox[c][17mm][c]{0.9\linewidth}{\centering\color{white}\bfseries\TeamName}}\par\medskip
\DeskName
\end{minipage}
\par\bigskip
{\color{MemoBlue}\hrule height 0.5pt}\medskip
{\large\KeyFinding}\par\medskip
\input{sections/content.tex}
\end{document}
"""
(REPORT/"main.tex").write_text(main,encoding="utf-8")
helper=pathlib.Path(r"C:/Users/Lenovo/.kimi-code/skills/latex/scripts/compile_pdf.py")
run=subprocess.run(["python",str(helper),str(REPORT/"main.tex")],cwd=REPORT,text=True,capture_output=True)
(FINAL/"latex-build.log").write_text(run.stdout+run.stderr,encoding="utf-8")
if run.returncode: raise SystemExit(run.stdout+run.stderr)
shutil.copyfile(REPORT/"main.pdf",FINAL/"time-limited-report.pdf")
print(json.dumps({"status":"compiled","pdf":str(FINAL/"time-limited-report.pdf"),"tables":table_no,"code_sha256":code_sha},indent=2))
