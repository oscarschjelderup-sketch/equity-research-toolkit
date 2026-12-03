"""Sum-of-the-parts of the DCF: what the existing estate is worth and what each roll-out block adds (nothing is saved).

Windows with Excel. The model is opened read-only and rebuilt step by step: (1) no new locations in any segment and, if
the case module defines SOTP['estate'], expansion capex and D&A reset to a no-expansion level; (2) expansion capex back;
(3)-(5) the openings of segment A, B and C back (= the base case). Each step records the DCF value per share, EV, equity
value, final-year revenue, EBIT adj. margin and locations, and the peak leverage. Model/map from EQR_MODEL / EQR_MAP, the
case module from EQR_CASE, output EQR_SOTP (default sotp_<case>.json – the deck's SOTP slide reads it).

Case module (optional):
    SOTP = dict(estate=dict(mcapex=[...8 values], da=[...8 values]),      # no-expansion level of these Drivers rows
                capex_label="New distribution centre", order="abc",
                labels={"a": "Segment A openings", "b": "Segment B roll-out", "c": "Segment C"},
                from_year=1,       # optional: the first n forecast years keep the base case (a year already mostly reported)
                rows_by_step={"estate": {"oth_var": [...8]}, "b": {...}})   # optional: Drivers rows set at a step (e.g. a segment's own cost
                                   # share that depends on the store mix of that step); the last step must leave the base case
"""
import importlib
import json
import os
import sys

import win32com.client as w32
import xl_retry
xl_retry.rerun_on_busy(__file__)   # Excel busy (RPC_E_CALL_REJECTED): the run is started again, at most three times

MB = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, MB)
CASE = os.environ.get("EQR_CASE", "example_data")
MODEL = os.path.join(MB, os.environ.get("EQR_MODEL", "model_final.xlsx"))
OUT = os.path.join(MB, os.environ.get("EQR_SOTP", f"sotp_{CASE.replace('_data', '')}.json"))
reg = json.load(open(os.path.join(MB, os.environ.get("EQR_MAP", "model_map.json")), encoding="utf8"))
C = lambda sheet, key: reg["cells"][f"{sheet}|{key}"]
R = lambda sheet, key: reg["rows"][f"{sheet}|{key}"]
cfg = getattr(importlib.import_module(CASE), "SOTP", None) or {}
order = cfg.get("order", "abc")
labels = cfg.get("labels", {})
FCOLS = "LMNOPQRS"

xl = w32.DispatchEx("Excel.Application")
xl.Visible = False
xl.DisplayAlerts = False
steps = []
out = {}
try:
    wb = xl.Workbooks.Open(MODEL, 0, True)
    ws = lambda n: wb.Worksheets(n)
    model, dcf = ws("Model"), ws("DCF")
    seg_name = {k: ws("Inputs").Range(C("Inputs", f"seg_{k}")).Value for k in "abc"}

    def getrow(sheet, key):
        r = R(sheet, key)
        return [ws(sheet).Range(f"{c}{r}").Value for c in FCOLS]

    def setrow(sheet, key, vals):
        r = R(sheet, key)
        for c, v in zip(FCOLS, vals):
            ws(sheet).Range(f"{c}{r}").Value = v

    def snap(tag, kind, seg, stores=0.0):
        xl.CalculateFull()
        lev = [v for v in getrow("Model", "lev") if isinstance(v, (int, float))]
        v = dict(tag=tag, kind=kind, seg=seg, stores=stores,
                 dcf=dcf.Range(C("DCF", "dcf_ps")).Value, ev=dcf.Range(C("DCF", "ev")).Value, eq=dcf.Range(C("DCF", "eq")).Value,
                 rev_last=model.Range(f"S{R('Model', 'is_rev')}").Value,
                 ebit_m_last=model.Range(f"S{R('Model', 'ebit_adj_m')}").Value,
                 loc_last=model.Range(f"S{R('Model', 'loc')}").Value, lev_max=max(lev) if lev else None,
                 status=ws("Checks").Range(C("Checks", "master")).Value)
        steps.append(v)
        print(f"{tag:40s} DCF {v['dcf']:6.1f}  EV {v['ev']:7,.0f}  rev {v['rev_last']:6,.0f}  EBIT adj m {v['ebit_m_last']:.1%}  "
              f"loc {v['loc_last']:.0f}  lev {v['lev_max']:.1f}x  {v['status']}")

    base_net = {k: getrow("Drivers", f"b_net_{k}") for k in "abc"}
    est = cfg.get("estate") or {}
    base_rows = {key: getrow("Drivers", f"b_{key}") for key in est}
    keep = int(cfg.get("from_year", 0))       # openings and capex of the first `keep` forecast years stay as in the base case
    for k in "abc":
        setrow("Drivers", f"b_net_{k}", list(base_net[k][:keep]) + [0] * (8 - keep))
    for key, vals in est.items():
        setrow("Drivers", f"b_{key}", list(base_rows[key][:keep]) + list(vals)[keep:])
    by_step = cfg.get("rows_by_step") or {}

    def step_rows(k):
        for key, vals in (by_step.get(k) or {}).items():
            setrow("Drivers", f"b_{key}", list(vals))

    step_rows("estate")
    snap("Existing estate", "total", "estate")
    if est:
        for key in est:
            setrow("Drivers", f"b_{key}", base_rows[key])
        step_rows("capex")
        snap(cfg.get("capex_label", "Expansion capex"), "delta", "capex")
    for k in order:
        setrow("Drivers", f"b_net_{k}", base_net[k])
        n = sum(v for v in base_net[k][keep:] if isinstance(v, (int, float)) and v > 0)
        step_rows(k)
        snap(labels.get(k, f"{seg_name[k]} openings"), "delta", k, stores=n)
    out = dict(case=CASE, price=ws("Inputs").Range(C("Inputs", "price")).Value, shares=dcf.Range(C("DCF", "shares")).Value,
               last_year=model.Range("S5").Value, from_year=keep, steps=steps)
    wb.Close(False)
finally:
    xl.Quit()
json.dump(out, open(OUT, "w", encoding="utf8"), indent=1, default=str)
print("saved", OUT)
