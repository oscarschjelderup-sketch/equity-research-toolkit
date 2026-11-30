"""What-if runs for the Borr Drilling case: change one input at a time in Excel and record value, target and rating (nothing is saved).

Windows with Excel. Written for this case (the generic whatif_runs.py carries the SATS runs): the day rate on open days and the open-day
utilisation, opex per rig-day, the Prospector 5 claim at zero / expected / full, a USD 200m equity raise at -15 %, the terminal value at each
rig-value anchor, WACC and its inputs (specific premium flip, rf on its 3-month average, ERP, target D/V), the fleet life, a refinancing at
+1pp, no Aramco award and the full bear and bull story paths from borr_data (the rig-by-rig build). Every story run writes the full driver
paths of the same build as the base, and the Python replica's value is stored next to Excel's (they must agree).
Model/map from EQR_MODEL / EQR_MAP; output EQR_WHATIF (default whatif_runs_borr.json)."""
import json
import os

import win32com.client as w32

import borr_data as E

MB = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(MB, os.environ.get("EQR_MODEL", "borr_final.xlsx"))
OUT = os.path.join(MB, os.environ.get("EQR_WHATIF", "whatif_runs_borr.json"))
reg = json.load(open(os.path.join(MB, os.environ.get("EQR_MAP", "model_map_borr.json")), encoding="utf8"))
C = lambda sheet, key: reg["cells"][f"{sheet}|{key}"]       # noqa: E731
R = lambda sheet, key: reg["rows"][f"{sheet}|{key}"]        # noqa: E731
COLS = "LMNOPQRS"
ROWKEY = dict(volA="b_vol_a", priceA="b_px_a", priceB="b_px_b", priceC="b_px_c", cogs="b_cogs", cpi="b_cpi", da="b_da", mcapex="b_mcapex",
              nwc="b_nwc", tax="b_tax", rate_debt="b_rdebt")

xl = w32.DispatchEx("Excel.Application")
xl.Visible = False
xl.DisplayAlerts = False
res = {}
try:
    wb = xl.Workbooks.Open(MODEL, 0, True)
    ws = lambda n: wb.Worksheets(n)      # noqa: E731
    model = ws("Model")

    def snap(tag, note="", expect=None):
        xl.CalculateFull()
        d = ws("DCF")
        g = lambda key, col: model.Range(f"{col}{R('Model', key)}").Value      # noqa: E731
        v = dict(dcf=d.Range(C("DCF", "dcf_ps")).Value, tp=d.Range(C("DCF", "tp")).Value, rating=d.Range(C("DCF", "rating")).Value,
                 ebitda27=g("ebitda", "M"), ebitda28=g("ebitda", "N"), eps27=g("eps", "M"), eps33=g("eps", "S"), nibd27=g("nibd", "M"),
                 status=ws("Checks").Range(C("Checks", "master")).Value, note=note, replica=expect)
        res[tag] = v
        print(f"{tag[:80]:80s} DCF {v['dcf']:6.2f}  TP {v['tp']:5.1f} {v['rating']:4s}  EBITDA27 {v['ebitda27']:6.0f}  "
              f"{'' if expect is None else f'replica {expect:6.2f}'}  {v['status']}")

    def getrow(key):
        r = R("Drivers", key)
        return [ws("Drivers").Range(f"{c}{r}").Value for c in COLS]

    def setrow(key, vals):
        r = R("Drivers", key)
        for c, v in zip(COLS, vals):
            ws("Drivers").Range(f"{c}{r}").Value = v

    def run(tag, rows=None, cells=None, note="", expect=None):
        undo_r, undo_c = [], []
        for key, vals in (rows or {}).items():
            undo_r.append((key, getrow(key)))
            setrow(key, vals)
        for sheet, key, val in (cells or []):
            rng = ws(sheet).Range(C(sheet, key))
            undo_c.append((rng, rng.Formula))
            rng.Value = val
        snap(tag, note, expect)
        for key, vals in reversed(undo_r):
            setrow(key, vals)
        for rng, f in reversed(undo_c):
            if f in ("", None):
                rng.ClearContents()
            else:
                rng.Formula = f

    def story(tag, drv, note="", expect=None):
        rows = {ROWKEY[k]: v for k, v in drv.items() if k in ROWKEY}
        run(tag, rows, cells=[("Drivers", "lt_tax_in", round(drv["lt_tax"], 6))], note=note, expect=expect)

    snap("Base case", expect=round(E._wb_value(E._wbkeys(E.BASE))[0], 3))
    X = E.WHATIF_EXPECT
    story("Day rate on open days -10 % (every year from 2027E)", E.WHATIF_STORY["open_rate_m10"], expect=X["open_rate_m10"])
    story("Day rate on open days +10 % (every year from 2027E)", E.WHATIF_STORY["open_rate_p10"], expect=X["open_rate_p10"])
    story("Utilisation of open days -5pp (every year from 2027E)", E.WHATIF_STORY["util_m5"], expect=X["util_m5"])
    story("Utilisation of open days +5pp (every year from 2027E)", E.WHATIF_STORY["util_p5"], expect=X["util_p5"])
    story("Opex USD 65k per working rig-day (2027; base 73.7k)", E.WHATIF_STORY["opex_65"], expect=X["opex_65"])
    story("Opex USD 80k per working rig-day (2027; base 73.7k)", E.WHATIF_STORY["opex_80"], expect=X["opex_80"])
    story("2027 open-day utilisation at the contract evidence (45 %, not solved to the guidance)", E.WHATIF_STORY["u27_evidence"], expect=X["u27_evidence"])
    story("No Aramco award (Groa stays idle unless the open-day pool finds it work)", E.WHATIF_STORY["no_aramco"], expect=X["no_aramco"])
    oa = ws("Inputs").Range(C("Inputs", "other_adj")).Value
    run("Prospector 5 claim at zero", cells=[("Inputs", "other_adj", oa - E.P5["expected"])], note=f"expected value {E.P5['expected']:.1f} removed")
    run("Prospector 5 claim at its expected value (base)", note=f"{E.P5['expected']:.1f} = 90 % x (200 - 5) - 10")
    run("Prospector 5 claim paid in full (USD 200m, no deductible or uninsured costs)", cells=[("Inputs", "other_adj", oa - E.P5["expected"] + 200.0)])
    er = E.SCN["bear"]["equity_raise"]
    new_sh = er["usd"] / (E.PRICE_USD * (1 - er["discount"]))
    dil = ws("Inputs").Range(C("Inputs", "dilutive")).Value
    run("USD 200m equity raise at -15 % (USD 3.54, 56.4m new shares, 3 % fees) on the base case",
        cells=[("Inputs", "other_adj", oa + er["usd"] * (1 - er["fees"])), ("Inputs", "dilutive", dil + new_sh)], note=f"{new_sh:.1f}m new shares")
    for lab, d in E.WHATIF_ANCHOR.items():
        story(f"Terminal value = the fleet at {lab}", d, note="explicit 2026E-2033E cash flows + 28 rigs sold at the anchor (inflated 2 % a year) at end-2033E",
              expect=E.WHATIF_ANCHOR_EXPECT[lab])
    story("Fleet life 30 years (Borr's book life) in the run-off", E.WHATIF_LIFE[30], expect=round(E._wb_value(E.WHATIF_LIFE[30])[0], 3))
    story("Fleet life 40 years in the run-off", E.WHATIF_LIFE[40], expect=round(E._wb_value(E.WHATIF_LIFE[40])[0], 3))
    w = ws("WACC").Range(C("WACC", "wacc")).Value
    for d, (wn, drv) in sorted(E.WHATIF_WACC.items(), reverse=True):
        rows = {ROWKEY[k]: v for k, v in drv.items() if k in ROWKEY}
        run(f"WACC {d * 100:+.0f}pp ({wn * 100:.1f} %), the run-off re-valued at that WACC", rows,
            cells=[("WACC", "wacc_ovr", round(wn, 6)), ("Drivers", "lt_tax_in", round(drv["lt_tax"], 6))], expect=X[f"wacc{d:+.2f}"])
    run("Specific risk premium 1.0 % (base 0 %)", cells=[("WACC", "specific", 0.01)])
    run("Debt tax shield at the terminal tax rate (base: none)", cells=[("WACC", "tax", round(E.TERMINAL["tax"], 6))])
    run("Beta: Borr's own NYSE regression (Blume, unlevered at market D/E: 0.44)", cells=[("WACC", "bu_ovr", 0.44)])
    run("Beta: peers excluding the Saudi peers and COSL (unlevered median 0.926)", cells=[("WACC", "bu_ovr", 0.926)])
    run("Cost of debt at the notes' market yield (~11.1 %) and debt at fair value (2 368.8, Q3-26 note 20)",
        cells=[("WACC", "spread", round(0.111 - 0.0494, 4)), ("Inputs", "other_adj", oa + (2534.4 - 2368.8))])
    run("Risk-free rate at its 3-month average (5.02 %)", cells=[("WACC", "rf", 0.0502)])
    run("Equity risk premium 4.5 %", cells=[("WACC", "erp", 0.045)])
    run("Equity risk premium 5.5 %", cells=[("WACC", "erp", 0.055)])
    run("Target D/V 30 % (the peers' median at market)", cells=[("WACC", "dv_target", 0.30)])
    run("Target D/V 55 % (closer to today's 64 %)", cells=[("WACC", "dv_target", 0.55)])
    story("Interest rate +1pp on the 2032-33 refinancing (EPS; FCFF and DCF unchanged)", E.WHATIF_REFI)
    story("Bear story: Middle East disrupted, Mexico slow, open-day rates -10 % (before the equity raise)", E.WHATIF_STORY["bear"], expect=X["bear"])
    story("Bull story: Aramco awards, open-day rates +10 % (154k in 2029)", E.WHATIF_STORY["bull"], expect=X["bull"])
    run("100 % DCF (no peer weight)", cells=[("Inputs", "w_dcf", 1.0)])
    wb.Close(False)
finally:
    xl.Quit()
json.dump(res, open(OUT, "w", encoding="utf8"), indent=1, default=str, ensure_ascii=False)
print("saved", OUT)
