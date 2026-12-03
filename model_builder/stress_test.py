"""Flip model switches in Excel (without saving) and confirm checks stay clean and outputs react sensibly."""
import json
import os
import win32com.client as w32
import xl_retry
xl_retry.rerun_on_busy(__file__)   # Excel busy (RPC_E_CALL_REJECTED): the run is started again, at most three times

RESULTS = []  # every snapshot, written to EQR_STRESS (default stress_<case>.json) so the report builder can read it
KIND = ["base"]

reg = json.load(open(os.environ.get("EQR_MAP", "model_map.json"), encoding="utf8"))
C = lambda sheet, key: reg["cells"][f"{sheet}|{key}"]
xl = w32.DispatchEx("Excel.Application")
xl.Visible = False
xl.DisplayAlerts = False
try:
    wb = xl.Workbooks.Open(os.path.abspath(os.environ.get("EQR_MODEL", "model_final.xlsx")), 0, True)
    inp, dcf, chk, sens = (wb.Worksheets(n) for n in ("Inputs", "DCF", "Checks", "Sensitivity"))

    def snap(tag):
        xl.CalculateFull()
        vals = dict(dcf=dcf.Range(C("DCF", "dcf_ps")).Value, tp=dcf.Range(C("DCF", "tp")).Value,
                    rating=dcf.Range(C("DCF", "rating")).Value, ctr=sens.Range(C("Sensitivity", "center1")).Value,
                    status=chk.Range(C("Checks", "master")).Value)
        errs = [chk.Range(f"C{r}").Value for r in range(7, 40) if chk.Range(f"E{r}").Value == "ERROR"]
        warns = [chk.Range(f"B{r}").Value for r in range(7, 40) if chk.Range(f"E{r}").Value == "WARNING"]
        print(f"{tag:38s} DCF {vals['dcf']:7.2f}  centre {vals['ctr']:7.2f}  TP {vals['tp']:6.1f}  "
              f"{vals['rating']:4s}  {vals['status']}  {errs if errs else ''}"
              + (f"  warnings: check {', '.join(str(int(w)) for w in warns)}" if warns else ""))
        RESULTS.append(dict(tag=tag, kind=KIND[0], dcf=vals["dcf"], tp=vals["tp"], rating=vals["rating"], status=vals["status"],
                            errors=[str(e) for e in errs], warnings=[int(w) for w in warns]))
        return vals

    base = snap("Base (as delivered)")
    KIND[0] = "switch"
    # round trips: put each market-implied value back into the model – the DCF must equal the share price
    rd = wb.Worksheets("Reverse_DCF")
    price = inp.Range(C("Inputs", "price")).Value
    # base values of the inputs the tests change – restored from the model, not hard-coded
    vd0 = inp.Range(C("Inputs", "val_date")).Value
    vd0 = f"{vd0.year:04d}-{vd0.month:02d}-{vd0.day:02d}"
    pl0, py0 = inp.Range(C("Inputs", "peer_lease")).Value, inp.Range(C("Inputs", "peer_year")).Value
    rm0 = int(inp.Range(C("Inputs", "rev_mode")).Value or 2)   # the case's own revenue build; the mode test flips it and the next test restores it
    capl0 = wb.Worksheets("Drivers").Range(f"L{reg['rows']['Drivers|b_capex_loc']}").Value
    hist = wb.Worksheets("Hist")
    pers_tot = hist.Range(f"K{reg['rows']['Hist|pers_pct']}").Value
    oth_tot = hist.Range(f"K{reg['rows']['Hist|oth_pct']}").Value
    trips = [("margin shift -> EBITDA margin override", "Sensitivity", "ovr_margin", rd.Range(C("Reverse_DCF", "rd_dm")).Value),
             ("growth shift -> growth override", "Sensitivity", "ovr_growth", rd.Range(C("Reverse_DCF", "rd_dg")).Value),
             ("WACC -> WACC override", "WACC", "wacc_ovr", rd.Range(C("Reverse_DCF", "rd_wacc")).Value)]
    for tag, sheet, key, v in trips:
        if not isinstance(v, (int, float)):                   # a driver the reverse DCF cannot solve (e.g. outside the Sensitivity grid): nothing to put back
            print(f"Round trip: {tag:40s} not solvable ({v!r}) – skipped")
            continue
        cell = wb.Worksheets(sheet).Range(C(sheet, key))
        cell.Value = v
        xl.CalculateFull()
        print(f"Round trip: {tag:40s} value {v:.5f}  DCF {dcf.Range(C('DCF', 'dcf_ps')).Value:8.3f}  share price {price:.2f}")
        cell.ClearContents()
    g_in = wb.Worksheets("Drivers").Range(C("Drivers", "tg_in"))
    g0 = g_in.Value
    _rg = rd.Range(C("Reverse_DCF", "rd_g")).Value
    if isinstance(_rg, (int, float)):
        g_in.Value = _rg
        xl.CalculateFull()
        print(f"Round trip: {'terminal growth -> Drivers D':40s} value {g_in.Value:.5f}  DCF {dcf.Range(C('DCF', 'dcf_ps')).Value:8.3f}  "
              f"share price {price:.2f}")
        g_in.Value = g0
        xl.CalculateFull()
    else:
        print(f"Round trip: {'terminal growth -> Drivers D':40s} not solvable ({_rg!r}) – skipped")
    tests = [
        ("Scenario = Bear", [("Inputs", "scenario", "Bear")]),
        ("Scenario = Bull", [("Inputs", "scenario", "Bull")]),
        (f"Revenue mode {3 - rm0} ({'segments' if rm0 == 2 else 'locations'})", [("Inputs", "scenario", "Base"), ("Inputs", "rev_mode", 3 - rm0)]),
        ("Mid-year off", [("Inputs", "rev_mode", rm0), ("Inputs", "midyear", 0)]),
        ("Terminal FCFF method 2", [("Inputs", "midyear", 1), ("Inputs", "tv_method", 2)]),
        ("50/50 Gordon / exit multiple", [("Inputs", "tv_method", 1), ("Inputs", "w_gordon", 0.5)]),
        ("Peer basis ex leases, FY1", [("Inputs", "w_gordon", 1.0), ("Inputs", "peer_lease", 0), ("Inputs", "peer_year", 1)]),
        ("No 12m roll-forward, 100% DCF", [("Inputs", "peer_lease", pl0), ("Inputs", "peer_year", py0), ("Inputs", "roll12", 0),
                                           ("Inputs", "w_dcf", 1.0)]),
        ("WACC override 10%", [("Inputs", "roll12", 1), ("Inputs", "w_dcf", 0.7), ("WACC", "wacc_ovr", 0.10)]),
        ("Valuation date 01.03.2026", [("WACC", "wacc_ovr", None), ("Inputs", "val_date", "2026-03-01")]),
        ("Share price +25%", [("Inputs", "val_date", vd0), ("Inputs", "price", round(price * 1.25, 2))]),
        ("WACC on modelled capital structure", [("Inputs", "price", price), ("WACC", "cs_mode", 2)]),
        ("Buybacks off (cash builds up)", [("WACC", "cs_mode", 1), ("Drivers", "bb_on_in", 0)]),
        ("Sales-to-capital 1.0x (capital-heavy growth)", [("Drivers", "bb_on_in", 1), ("Drivers", "row:b_s2c", 1.0)]),
        ("Capex per new location +50%", [("Drivers", "row:b_capex_loc", round(capl0 * 1.5, 1))]),
        ("Fixed cost shares 0% (all costs variable)", [("Drivers", "row:b_s2c", 2.0), ("Drivers", "pers_fixsh_in", 0.0),
                                                       ("Drivers", "oth_fixsh_in", 0.0), ("Drivers", "row:b_pers_var", round(pers_tot, 4)),
                                                       ("Drivers", "row:b_oth_var", round(oth_tot, 4))]),
    ]
    for tag, changes in tests:
        for sheet, key, v in changes:
            if key.startswith("row:"):
                rr = reg["rows"][f"{sheet}|{key[4:]}"]
                rng = wb.Worksheets(sheet).Range(f"L{rr}:S{rr}")
            else:
                rng = wb.Worksheets(sheet).Range(C(sheet, key))
            if v is None:
                rng.ClearContents()
            elif isinstance(v, str) and v[:2] == "20":
                rng.Formula = f"=DATE({v[:4]},{int(v[5:7])},{int(v[8:10])})"
            else:
                rng.Value = v
        snap(tag)
    wb.Close(False)

    # ---- research-driven stresses (docs/research/03 failure modes; ANALYSE.md): each from a fresh copy of the model
    import importlib
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    meta = getattr(importlib.import_module(os.environ.get("EQR_CASE", "example_data")), "META", {}) or {}
    print()
    print("Research-driven stresses (ANALYSE.md):")
    KIND[0] = "research"
    wb = xl.Workbooks.Open(os.path.abspath(os.environ.get("EQR_MODEL", "model_final.xlsx")), 0, True)
    inp, dcf, chk, sens = (wb.Worksheets(n) for n in ("Inputs", "DCF", "Checks", "Sensitivity"))
    drv, model, hist = wb.Worksheets("Drivers"), wb.Worksheets("Model"), wb.Worksheets("Hist")
    rr = lambda key: reg["rows"][key]  # noqa: E731
    hist_m = [model.Range(f"{c}{rr('Model|ebit_adj_m')}").Value for c in "EFGHIJK"]
    hist_m = [v for v in hist_m if isinstance(v, (int, float))]
    if len(hist_m) < 3 and meta.get("margin_hist_ebit_adj"):     # short accounting history: the case's own through-cycle series (stated in META)
        hist_m = list(meta["margin_hist_ebit_adj"])
    last_m = model.Range(f"S{rr('Model|ebit_adj_m')}").Value
    nwc_last = hist.Range(f"K{rr('Hist|nwc_pct')}").Value
    stresses = [
        ("#4 margins revert to the last-3-year mean*", [("Sensitivity", "ovr_margin", round(-(last_m - sum(hist_m[-3:]) / 3), 4))]),
        ("#17 NWC/sales held at the last actual", [("Drivers", "row:b_nwc", round(nwc_last, 4))]),
        ("#21 WACC +1pp", [("WACC", "wacc_ovr", round(wb.Worksheets("WACC").Range(C("WACC", "wacc")).Value + 0.01, 4))]),
        ("#5 RONIC = WACC in the terminal value", [("Drivers", "ronic_in", round(wb.Worksheets("WACC").Range(C("WACC", "wacc")).Value, 4))]),
    ]
    if meta.get("sector") in ("salmon", "eandp"):
        tax0 = drv.Range(f"L{rr('Drivers|b_tax')}").Value
        stresses.append(("#16 effective tax +15pp", [("Drivers", "row:b_tax", round(tax0 + 0.15, 4))]))
    for tag, changes in stresses:
        undo = []
        for sheet, key, v in changes:
            if key.startswith("row:"):
                rng = wb.Worksheets(sheet).Range(f"L{reg['rows'][f'{sheet}|{key[4:]}']}:S{reg['rows'][f'{sheet}|{key[4:]}']}")
            else:
                rng = wb.Worksheets(sheet).Range(C(sheet, key))
            undo.append((rng, rng.Formula))
            rng.Value = v
        snap(tag)
        for rng, f in undo:
            rng.Formula = f
    print("* the margin override is a data-table input, so the workbook check on blank data-table inputs reports an ERROR by design")
    wb.Close(False)
finally:
    xl.Quit()
_case = os.environ.get("EQR_CASE", "example_data").replace("_data", "")
_out = os.environ.get("EQR_STRESS", f"stress_{_case}.json")
with open(_out, "w", encoding="utf8") as _f:
    json.dump(RESULTS, _f, indent=1, ensure_ascii=False)
print(f"{len(RESULTS)} runs written to {_out}")
