import json, base64, uuid
DISPLAY = "Ghana Maize Yield Explorer"
MODEL_ID = "<your-semantic-model-id>"
INK, INK2 = "#1F2A24", "#5B6660"
z = [0]
def vid(): return uuid.uuid4().hex[:20]
def lit(v): return {"expr": {"Literal": {"Value": v}}}
def s(v): return lit("'" + v.replace("'", "''") + "'")

def src(alias, table): return {"Name": alias, "Entity": table, "Type": 0}
def col(a, t, c): return {"Column": {"Expression": {"SourceRef": {"Source": a}}, "Property": c}, "Name": f"{t}.{c}"}
def mea(a, t, m): return {"Measure": {"Expression": {"SourceRef": {"Source": a}}, "Property": m}, "Name": f"{t}.{m}"}
def agg(a, t, c, f=0):
    fn = {0: "Sum", 1: "Avg"}[f]
    return {"Aggregation": {"Expression": {"Column": {"Expression": {"SourceRef": {"Source": a}}, "Property": c}}, "Function": f}, "Name": f"{fn}({t}.{c})"}
def expr_of(sel):
    return {k: v for k, v in sel.items() if k != "Name"}

def title(text, size=12):
    return {"title": [{"properties": {"show": lit("true"), "text": s(text), "fontColor": {"solid": {"color": lit(f"'{INK}'")}}, "fontSize": lit(f"{size}D")}}]}

def container(x, y, w, h, single):
    z[0] += 1000
    cfg = {"name": vid(), "layouts": [{"id": 0, "position": {"x": x, "y": y, "z": z[0], "width": w, "height": h}}], "singleVisual": single}
    return {"x": x, "y": y, "z": z[0], "width": w, "height": h, "config": json.dumps(cfg)}

def visual(vtype, x, y, w, h, froms, roles, ttl=None, order=None, objects=None, vc=None, colprops=None, filters=None):
    sel = []; proj = {}
    for role, items in roles.items():
        proj[role] = []
        for i, it in enumerate(items):
            sel.append(it); p = {"queryRef": it["Name"]}
            if role == "Category" and i == 0: p["active"] = True
            proj[role].append(p)
    q = {"Version": 2, "From": froms, "Select": sel}
    if order: q["OrderBy"] = [{"Direction": d, "Expression": expr_of(e)} for e, d in order]
    single = {"visualType": vtype, "projections": proj, "prototypeQuery": q, "drillFilterOtherVisuals": True}
    if objects: single["objects"] = objects
    if colprops: single["columnProperties"] = {k: {"displayName": v} for k, v in colprops.items()}
    vco = {}
    if ttl: vco.update(title(ttl))
    if vc: vco.update(vc)
    if vco: single["vcObjects"] = vco
    c = container(x, y, w, h, single)
    if filters: c["filters"] = json.dumps(filters)
    return c

def textbox(x, y, w, h, paras):
    ps = []
    for text, size, bold, color in paras:
        st = {"fontSize": f"{size}pt", "color": color, "fontFamily": "Segoe UI"}
        if bold: st["fontWeight"] = "bold"
        ps.append({"textRuns": [{"value": text, "textStyle": st}]})
    single = {"visualType": "textbox", "drillFilterOtherVisuals": True,
              "objects": {"general": [{"properties": {"paragraphs": ps}}]},
              "vcObjects": {"background": [{"properties": {"show": lit("false")}}], "border": [{"properties": {"show": lit("false")}}]}}
    return container(x, y, w, h, single)

def card(x, y, w, h, measure, label, table="National", alias="n"):
    return visual("card", x, y, w, h, [src(alias, table)], {"Values": [mea(alias, table, measure)]},
                  ttl=label, objects={"categoryLabels": [{"properties": {"show": lit("false")}}],
                                      "labels": [{"properties": {"color": {"solid": {"color": lit("'#1E7B4F'")}}, "fontSize": lit("28D")}}]})

def header(title_text, sub):
    return textbox(16, 8, 1248, 76, [(title_text, 18, True, INK), (sub, 10, False, INK2)])

SRC = "Sources: FAOSTAT (1961–2024) · MoFA-SRID district data (2013–2017) · CHIRPS satellite rainfall (1981–2024) · Analysis: Jones Yaw Kwamehene"
n = src("n", "National"); p = src("p", "Peers"); r = src("r", "Regions"); rs = src("s", "RegionSummary")

# ---------- Page 1: Overview
p1 = [header("Ghana maize: yields have tripled since the early 1980s", SRC)]
cw, gap = 302, 14
cards = [("Avg yield 2022-24 (t/ha)", "Average yield 2022–24 (t/ha)"),
         ("Yield growth since early 1980s", "Yield growth vs 1981–83"),
         ("Production 2024 (million t)", "Production 2024 (million tonnes)"),
         ("Rain explains yield swings", "Yield swings explained by rain")]
for i, (m, lbl) in enumerate(cards):
    p1.append(card(16 + i * (cw + gap), 92, cw, 112, m, lbl))
p1.append(visual("lineChart", 16, 218, 820, 486, [n],
                 {"Category": [col("n", "National", "Year")], "Y": [mea("n", "National", "Avg yield (t/ha)"), mea("n", "National", "Avg trend yield (t/ha)")]},
                 ttl="Yield per hectare against its long-run trend, 1961–2024",
                 objects={"legend": [{"properties": {"show": lit("true"), "position": s("Top")}}],
                          "categoryAxis": [{"properties": {"axisType": s("Scalar"), "showAxisTitle": lit("false"), "start": lit("1961D"), "end": lit("2024D")}}],
                          "valueAxis": [{"properties": {"showAxisTitle": lit("true"), "titleText": s("t/ha")}}]},
                 colprops={"National.Avg yield (t/ha)": "Actual yield", "National.Avg trend yield (t/ha)": "Long-run trend"}))
pe = mea("p", "Peers", "Peer yield (t/ha)")
p1.append(visual("clusteredBarChart", 850, 218, 414, 486, [p],
                 {"Category": [col("p", "Peers", "Country or region")], "Y": [pe]},
                 ttl="Ghana vs neighbours, avg yield 2022–24 (t/ha)", order=[(pe, 2)],
                 objects={"dataPoint": [{"properties": {"fill": {"solid": {"color": lit("'#9FB8A8'")}}}},
                                        {"properties": {"fill": {"solid": {"color": lit("'#1E7B4F'")}}},
                                         "selector": {"data": [{"scopeId": {"Comparison": {"ComparisonKind": 0,
                                             "Left": {"Column": {"Expression": {"SourceRef": {"Entity": "Peers"}}, "Property": "Country or region"}},
                                             "Right": {"Literal": {"Value": "'Ghana'"}}}}}]}}],
                          "labels": [{"properties": {"show": lit("true"), "labelDisplayUnits": lit("1D"), "labelPrecision": lit("2L")}}],
                          "valueAxis": [{"properties": {"show": lit("false")}}],
                          "categoryAxis": [{"properties": {"showAxisTitle": lit("false")}}]}))

# ---------- Page 2: Regions
p2 = [header("Regions: Eastern yields twice as much as Greater Accra (2013–2017)", SRC)]
p2.append(visual("slicer", 16, 92, 300, 112, [rs], {"Values": [col("s", "RegionSummary", "Rainfall zone")]},
                 ttl="Filter by rainfall zone", objects={"data": [{"properties": {"mode": s("Basic")}}], "header": [{"properties": {"show": lit("false")}}],
                                               "selection": [{"properties": {"singleSelect": lit("false")}}]},
                 filters=[{"name": "nb1", "expression": {"Column": {"Expression": {"SourceRef": {"Entity": "RegionSummary"}}, "Property": "Rainfall zone"}},
                           "filter": {"Version": 2, "From": [{"Name": "s", "Entity": "RegionSummary", "Type": 0}],
                                      "Where": [{"Condition": {"Not": {"Expression": {"In": {"Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "s"}}, "Property": "Rainfall zone"}}],
                                                                                              "Values": [[{"Literal": {"Value": "null"}}]]}}}}}]},
                           "type": "Categorical", "howCreated": 1}]))
ay = agg("s", "RegionSummary", "Avg yield (t/ha)", 0)
p2.append(visual("clusteredBarChart", 16, 218, 420, 486, [rs],
                 {"Category": [col("s", "RegionSummary", "Region")], "Y": [ay]},
                 ttl="Average yield by region, 2013–17 (t/ha)", order=[(ay, 2)],
                 objects={"labels": [{"properties": {"show": lit("true"), "labelPrecision": lit("2L")}}],
                          "valueAxis": [{"properties": {"show": lit("false")}}],
                          "categoryAxis": [{"properties": {"showAxisTitle": lit("false")}}]}))
sh = agg("s", "RegionSummary", "Share of production (%)", 0)
p2.append(visual("clusteredColumnChart", 450, 218, 814, 236, [rs],
                 {"Category": [col("s", "RegionSummary", "Region")], "Y": [sh]},
                 ttl="Share of national maize production, 2013–17 (%)", order=[(sh, 2)],
                 objects={"labels": [{"properties": {"show": lit("true"), "labelPrecision": lit("1L")}}],
                          "valueAxis": [{"properties": {"show": lit("false")}}],
                          "categoryAxis": [{"properties": {"showAxisTitle": lit("false")}}],
                          "dataPoint": [{"properties": {"fill": {"solid": {"color": lit("'#E09B12'")}}}}]}))
p2.append(visual("lineChart", 450, 468, 814, 236, [r, rs],
                 {"Category": [col("r", "Regions", "Year")], "Series": [col("s", "RegionSummary", "Rainfall zone")], "Y": [mea("r", "Regions", "Regional yield (t/ha)")]},
                 ttl="Yield by rainfall zone, 2013–17 (t/ha)",
                 objects={"legend": [{"properties": {"show": lit("true"), "position": s("Top")}}],
                          "categoryAxis": [{"properties": {"axisType": s("Categorical"), "showAxisTitle": lit("false")}}],
                          "valueAxis": [{"properties": {"showAxisTitle": lit("false")}}]}))
p2.append(card(330, 92, 304, 112, "Regional yield (t/ha)", "Yield 2013–17 (t/ha)", "Regions", "r"))
p2.append(card(646, 92, 304, 112, "Regional production (million t)", "Production 2013–17 (million t)", "Regions", "r"))
p2.append(card(962, 92, 302, 112, "Regional area (million ha)", "Area harvested 2013–17 (million ha)", "Regions", "r"))

# ---------- Page 3: Rainfall
p3 = [header("Rainfall: wet years help, but rain explains only about 17% of yield swings", SRC)]
p3.append(card(16, 92, 300, 112, "Rain explains yield swings", "Explained by rain (R²)"))
p3.append(textbox(330, 92, 934, 112, [
    ("How to read this page", 11, True, INK),
    ("Each point is one year (1981–2024). Rain anomaly = main-season rainfall vs the 1991–2020 normal, weighted by where maize is grown. Yield vs trend = how far that year's yield sat above or below its long-run trend.", 10, False, INK2),
    ("A 10% wetter season lifts yield by about 4% on average. 1983 (a severe drought year) is the main outlier.", 10, False, INK2)]))
ax = agg("n", "National", "Rain anomaly (%)", 0); ayt = agg("n", "National", "Yield vs trend (%)", 0)
p3.append(visual("scatterChart", 16, 218, 620, 486, [n],
                 {"Category": [col("n", "National", "Year")], "X": [ax], "Y": [ayt]},
                 ttl="Rain anomaly vs yield vs trend, one point per year (%)",
                 objects={"categoryLabels": [{"properties": {"show": lit("false")}}],
                          "dataPoint": [{"properties": {"fill": {"solid": {"color": lit("'#2F6FB5'")}}}}],
                          "trend": [{"properties": {"show": lit("true"), "lineColor": {"solid": {"color": lit("'#C8414B'")}}}}],
                          "categoryAxis": [{"properties": {"showAxisTitle": lit("true"), "titleText": s("Main-season rain vs normal (%)")}}],
                          "valueAxis": [{"properties": {"showAxisTitle": lit("true"), "titleText": s("Yield vs trend (%)")}}]}))
p3.append(visual("clusteredColumnChart", 650, 218, 614, 486, [n],
                 {"Category": [col("n", "National", "Year")], "Y": [ax]},
                 ttl="Main-season rainfall vs normal, 1981–2024 (%)",
                 objects={"categoryAxis": [{"properties": {"axisType": s("Scalar"), "showAxisTitle": lit("false"), "start": lit("1980D"), "end": lit("2025D")}}],
                          "labels": [{"properties": {"show": lit("false")}}],
                          "valueAxis": [{"properties": {"showAxisTitle": lit("false")}}],
                          "dataPoint": [{"properties": {"fill": {"solid": {"color": lit("'#2F6FB5'")}}}}]}))

def section(name, disp, vcs, ordinal):
    return {"name": name, "displayName": disp, "displayOption": 1, "width": 1280, "height": 720, "ordinal": ordinal,
            "config": json.dumps({"objects": {"background": [{"properties": {"color": {"solid": {"color": lit("'#F4F6F3'")}}, "transparency": lit("0D")}}]}}),
            "filters": "[]", "visualContainers": vcs}

report = {
    "config": json.dumps({"version": "5.43", "themeCollection": {"customTheme": {"name": "GhanaMaize_theme.json", "version": "5.43", "type": 1}},
                          "activeSectionIndex": 0, "defaultDrillFilterOtherVisuals": True,
                          "settings": {"useStylableVisualContainerHeader": True, "exportDataMode": 1}}),
    "layoutOptimization": 0,
    "resourcePackages": [{"resourcePackage": {"name": "RegisteredResources", "type": 1, "disabled": False,
                                              "items": [{"type": 202, "path": "GhanaMaize_theme.json", "name": "GhanaMaize_theme.json"}]}}],
    "sections": [section("overview001", "Overview", p1, 0), section("regions002", "Regions", p2, 1), section("rainfall003", "Rainfall", p3, 2)],
    "filters": "[]"}
pbir = {"version": "1.0", "datasetReference": {"byPath": None, "byConnection": {"connectionString": None, "pbiServiceModelId": None, "pbiModelVirtualServerName": "sobe_wowvirtualserver", "pbiModelDatabaseName": MODEL_ID, "name": "EntityDataSource", "connectionType": "pbiServiceXmlaStyleLive"}}}
theme = open("../GhanaMaize_theme.json").read()
b64 = lambda t: base64.b64encode(t.encode()).decode()
body = {"displayName": DISPLAY, "description": "Ghana maize yield, regions and rainfall (FAOSTAT, MoFA-SRID, CHIRPS). Built by Jones Yaw Kwamehene.",
        "definition": {"parts": [
            {"path": "definition.pbir", "payload": b64(json.dumps(pbir)), "payloadType": "InlineBase64"},
            {"path": "report.json", "payload": b64(json.dumps(report)), "payloadType": "InlineBase64"},
            {"path": "StaticResources/RegisteredResources/GhanaMaize_theme.json", "payload": b64(theme), "payloadType": "InlineBase64"}]}}
open("../report_body.json", "w").write(json.dumps(body))
print(len(json.dumps(body)))
