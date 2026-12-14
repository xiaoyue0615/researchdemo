import csv, hashlib, json, pathlib, subprocess

FINAL = pathlib.Path(__file__).resolve().parent
RUN = FINAL.parents[1]
PROJECT = RUN.parents[2]
ARTIFACT = RUN / "attempts/attempt-0001-data-researcher/artifact.json"
RUNTIME = pathlib.Path(r"C:/Users/Lenovo/.kimi-code/plugins/managed/zxy/runtime/cli.py")
CODE = RUNTIME.parent / "calculations.py"
DATA = json.loads(ARTIFACT.read_text(encoding="utf-8"))
N = DATA["normalized_figures"]
REQ = FINAL / "calculations/requests"
RES = FINAL / "calculations/results"
REQ.mkdir(parents=True, exist_ok=True)
RES.mkdir(parents=True, exist_ok=True)
CODE_SHA = hashlib.sha256(CODE.read_bytes()).hexdigest()
ROUNDING = "50-digit Decimal calculation; 28-significant-digit final presentation"

annual = {m["metric"]: m["values"] for m in N["annual_income_statement"]["metrics"]}
acf = {m["metric"]: m["values"] for m in N["annual_cash_flow_and_capital_allocation"]["metrics"]}
q1 = {m["metric"]: m["values"] for m in N["q1_income_statement"]["metrics"]}
qcf = {m["metric"]: m["values"] for m in N["q1_cash_flow_and_capital_allocation"]["metrics"]}
bs = {m["metric"]: m["values"] for m in N["annual_balance_sheet_fy2025_fy2026"]["metrics"]}
annual_periods = ["FY2024 ended 2024-06-30", "FY2025 ended 2025-06-30", "FY2026 ended 2026-06-30"]
q_periods = ["Q1 FY2027 ended 2026-09-30", "Q1 FY2026 ended 2025-09-30"]
A = N["annual_income_statement"]
AC = N["annual_cash_flow_and_capital_allocation"]
Q = N["q1_income_statement"]
QC = N["q1_cash_flow_and_capital_allocation"]
B = N["annual_balance_sheet_fy2025_fy2026"]
AZ = N["q1_revenue_by_product_and_service"]

specs = []
def figure(fid, key, value, period, definition, src, row, unit="USD millions"):
    return {"schema_version":"zxy.source-figure/v1","figure_id":fid,"input_key":key,
        "source_id":src["source_id"],"document_id":src["document_id"],"line_item":row,
        "period":period,"unit":unit,"currency":"USD","scale":"millions",
        "accounting_definition":definition,"value":str(value),"locator":src["locator"]+"; row="+row,
        "sha256":src["sha256"],"is_synthetic":False,"limitations":"Committed Data artifact normalization; reported GAAP/source-native fact."}

def add(cid, name, formula, inputs, figures, period):
    specs.append({"schema_version":"zxy.calculation/v1","calculation_id":cid,"name":name,
        "formula_id":formula,"formula_version":"v1","source_figures":figures,"period":period,
        "unit":"USD millions","currency":"USD","inputs":{k:str(v) for k,v in inputs.items()},
        "result":None,"rounding":ROUNDING,"code_artifact":"calculations.py","code_sha256":CODE_SHA})

def growth(cid, name, cur, prev, curp, prevp, src, row):
    add(cid,name,"growth",{"current":cur,"prior":prev},[
        figure(cid+"-cur","current",cur,curp,"current_value",src,row),
        figure(cid+"-prev","prior",prev,prevp,"prior_value",src,row)],{"current":curp,"prior":prevp})

def margin(cid, name, formula, num, den, period, src, numrow, denrow, definition):
    key = "operating_income" if formula == "operating_margin" else "net_income"
    add(cid,name,formula,{key:num,"revenue":den},[
        figure(cid+"-num",key,num,period,definition,src,numrow),
        figure(cid+"-den","revenue",den,period,"net_sales",src,denrow)],{"current":period})

def fcf(cid, name, cfo, capex, period, src):
    add(cid,name,"free_cash_flow",{"operating_cash_flow":cfo,"capital_expenditure":capex},[
        figure(cid+"-cfo","operating_cash_flow",cfo,period,"operating_cash_flow",src,"Net cash from operations"),
        figure(cid+"-capex","capital_expenditure",capex,period,"capital_expenditure_cash_outflow",src,"Additions to property and equipment")],{"current":period})

growth("revenue-growth-fy2025","FY2025 revenue growth",annual["Total revenue"][1],annual["Total revenue"][0],annual_periods[1],annual_periods[0],A,"Total revenue")
growth("revenue-growth-fy2026","FY2026 revenue growth",annual["Total revenue"][2],annual["Total revenue"][1],annual_periods[2],annual_periods[1],A,"Total revenue")
growth("revenue-growth-q1-fy2027","Q1 FY2027 revenue growth",q1["Total revenue"][0],q1["Total revenue"][1],q_periods[0],q_periods[1],Q,"Total revenue")
growth("azure-growth-q1-fy2027","Q1 FY2027 Azure revenue growth",AZ["values"]["Azure"][0],AZ["values"]["Azure"][1],q_periods[0],q_periods[1],AZ,"Azure")
for i, fy in enumerate(("fy2024","fy2025","fy2026")):
    margin("operating-margin-"+fy,fy.upper()+" operating margin","operating_margin",annual["Operating income"][i],annual["Total revenue"][i],annual_periods[i],A,"Operating income","Total revenue","operating_income")
for i, fy in enumerate(("fy2024","fy2025","fy2026")):
    fcf("fcf-"+fy,fy.upper()+" free cash flow",acf["Net cash from operations"][i],acf["Additions to property and equipment"][i],annual_periods[i],AC)
margin("operating-margin-q1-fy2027","Q1 FY2027 operating margin","operating_margin",q1["Operating income"][0],q1["Total revenue"][0],q_periods[0],Q,"Operating income","Total revenue","operating_income")
margin("net-margin-fy2026","FY2026 net margin","net_margin",annual["Net income"][2],annual["Total revenue"][2],annual_periods[2],A,"Net income","Total revenue","net_income")
margin("net-margin-q1-fy2027","Q1 FY2027 net margin","net_margin",q1["Net income"][0],q1["Total revenue"][0],q_periods[0],Q,"Net income","Total revenue","net_income")
fcf("fcf-q1-fy2027","Q1 FY2027 free cash flow",qcf["Net cash from operations"][0],qcf["Additions to property and equipment"][0],q_periods[0],QC)
fcf("fcf-q1-fy2026","Q1 FY2026 free cash flow",qcf["Net cash from operations"][1],qcf["Additions to property and equipment"][1],q_periods[1],QC)
add("current-ratio-fy2026","FY2026 current ratio","current_ratio",{"current_assets":bs["Total current assets"][1],"current_liabilities":bs["Total current liabilities"][1]},[
    figure("current-ratio-fy2026-ca","current_assets",bs["Total current assets"][1],annual_periods[2],"current_assets",B,"Total current assets"),
    figure("current-ratio-fy2026-cl","current_liabilities",bs["Total current liabilities"][1],annual_periods[2],"current_liabilities",B,"Total current liabilities")],{"current":annual_periods[2]})
add("cash-conversion-fy2026","FY2026 cash flow conversion","cash_flow_conversion",{"operating_cash_flow":acf["Net cash from operations"][2],"net_income":annual["Net income"][2]},[
    figure("cash-conversion-fy2026-cfo","operating_cash_flow",acf["Net cash from operations"][2],annual_periods[2],"operating_cash_flow",AC,"Net cash from operations"),
    figure("cash-conversion-fy2026-ni","net_income",annual["Net income"][2],annual_periods[2],"net_income",A,"Net income")],{"current":annual_periods[2]})
add("roe-average-fy2026","FY2026 return on average equity","return_on_average_capital",{"net_income":annual["Net income"][2],"opening_equity":bs["Total stockholders' equity"][0],"closing_equity":bs["Total stockholders' equity"][1]},[
    figure("roe-average-fy2026-ni","net_income",annual["Net income"][2],annual_periods[2],"net_income",A,"Net income"),
    figure("roe-average-fy2026-open","opening_equity",bs["Total stockholders' equity"][0],annual_periods[1],"opening_equity",B,"Total stockholders' equity"),
    figure("roe-average-fy2026-close","closing_equity",bs["Total stockholders' equity"][1],annual_periods[2],"closing_equity",B,"Total stockholders' equity")],{"current":annual_periods[2],"prior":annual_periods[1]})

index=[]
for spec in specs:
    cid=spec["calculation_id"]
    rp=REQ/(cid+".json"); op=RES/(cid+".json")
    rp.write_text(json.dumps({"schema_version":"zxy.calculation-request/v1","calculation":spec},indent=2)+"\n",encoding="utf-8")
    run=subprocess.run(["python",str(RUNTIME),"calculate","--request",str(rp)],capture_output=True,text=True)
    if run.returncode:
        raise RuntimeError(cid+": "+run.stdout+run.stderr)
    op.write_text(run.stdout,encoding="utf-8")
    result=json.loads(run.stdout)
    index.append({"calculation_id":cid,"formula_id":spec["formula_id"],"result":result["calculation"]["result"],"request_path":str(rp),"request_sha256":hashlib.sha256(rp.read_bytes()).hexdigest(),"result_path":str(op),"result_sha256":hashlib.sha256(op.read_bytes()).hexdigest()})
(FINAL/"calculations/index.json").write_text(json.dumps({"status":"calculated","evidence_label":"deterministic","count":len(index),"calculations":index},indent=2)+"\n",encoding="utf-8")

with (FINAL/"normalized-financial-data.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["period","revenue_usd_millions","operating_income_usd_millions","net_income_usd_millions","cfo_usd_millions","capex_cash_outflow_usd_millions"])
    for i,p in enumerate(annual_periods): w.writerow([p,annual["Total revenue"][i],annual["Operating income"][i],annual["Net income"][i],acf["Net cash from operations"][i],acf["Additions to property and equipment"][i]])
    for i,p in enumerate(q_periods): w.writerow([p,q1["Total revenue"][i],q1["Operating income"][i],q1["Net income"][i],qcf["Net cash from operations"][i],qcf["Additions to property and equipment"][i]])
print(json.dumps({"status":"complete","calculation_count":len(index),"index":str(FINAL/"calculations/index.json")},indent=2))
