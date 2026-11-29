"""What-if runs for the Europris case: change one input at a time in Excel and record value, target and rating (nothing is saved).

Windows with Excel. Written for this case (the generic whatif_runs.py carries the SATS runs): Norway like-for-like, gross margin, ÖoB worth
nothing / at the target / failing, currency on purchasing, opex, WACC, payout, openings and the full bear and bull story paths from
europris_data (the segment build). Model/map from EQR_MODEL / EQR_MAP; output EQR_WHATIF (default whatif_runs_europris.json)."""
import json
import os

import win32com.client as w32

import europris_data as E

MB = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(MB, os.environ.get("EQR_MODEL", "europris_final.xlsx"))
OUT = os.path.join(MB, os.environ.get("EQR_WHATIF", "whatif_runs_europris.json"))
reg = json.load(open(os.path.join(MB, os.environ.get("EQR_MAP", "model_map_europris.json")), encoding="utf8"))
C = lambda sheet, key: reg["cells"][f"{sheet}|{key}"]
R = lambda sheet, key: reg["rows"][f"{sheet}|{key}"]
COLS = "LMNOPQRS"
ROWKEY = dict(priceA="b_px_a", priceB="b_px_b", priceC="b_px_c", netA="b_net_a", netB="b_net_b", cogs="b_cogs", pers_var="b_pers_var",
              oth_var="b_oth_var", cpi="b_cpi", da="b_da", mcapex="b_mcapex", nwc="b_nwc", tax="b_tax", capex_loc="b_capex_loc")

xl = w32.DispatchEx("Excel.Application")
xl.Visible = False
xl.DisplayAlerts = False
res = {}
try:
    wb = xl.Workbooks.Open(MODEL, 0, True)
    ws = lambda n: wb.Worksheets(n)
    model = ws("Model")

    def snap(tag, note=""):
        xl.CalculateFull()
        d = ws("DCF")
        g = lambda key, col: model.Range(f"{col}{R('Model', key)}").Value
        v = dict(dcf=d.Range(C("DCF", "dcf_ps")).Value, tp=d.Range(C("DCF", "tp")).Value, rating=d.Range(C("DCF", "rating")).Value,
                 m30=g("ebit_adj_m", "P"), m33=g("ebit_adj_m", "S"), rev33=g("is_rev", "S"), eps26=g("eps", "L"), eps27=g("eps", "M"),
                 status=ws("Checks").Range(C("Checks", "master")).Value, note=note)
        res[tag] = v
        print(f"{tag[:78]:78s} DCF {v['dcf']:6.1f}  TP {v['tp']:5.0f} {v['rating']:4s}  EPS27 {v['eps27']:5.2f}  m2030 {v['m30']:.1%}  {v['status']}")

    def getrow(key):
        r = R("Drivers", key)
        return [ws("Drivers").Range(f"{c}{r}").Value for c in COLS]

    def setrow(key, vals):
        r = R("Drivers", key)
        for c, v in zip(COLS, vals):
            ws("Drivers").Range(f"{c}{r}").Value = v

    def run(tag, rows=None, cells=None, note=""):
        undo_r, undo_c = [], []
        for key, vals in (rows or {}).items():
            undo_r.append((key, getrow(key)))
            setrow(key, vals)
        for sheet, key, val in (cells or []):
            rng = ws(sheet).Range(C(sheet, key))
            undo_c.append((rng, rng.Formula))
            rng.Value = val
        snap(tag, note)
        for key, vals in reversed(undo_r):
            setrow(key, vals)
        for rng, f in reversed(undo_c):
            if f in ("", None):
                rng.ClearContents()
            else:
                rng.Formula = f

    snap("Base case")
    B = {k: getrow(ROWKEY[k]) for k in ROWKEY}
    shift = lambda key, dx, first=1: [x + (dx if i >= first else 0) for i, x in enumerate(B[key])]
    oa = ws("Inputs").Range(C("Inputs", "other_adj")).Value
    run("ÖoB worth nothing (its base-case value removed in the EV bridge)", cells=[("Inputs", "other_adj", oa - E.OOB_VALUE_BASE)],
        note=f"ÖoB base value {E.OOB_VALUE_BASE:.0f} NOKm")
    for key, tag in (("lfl_m1", "Norway like-for-like -1pp a year from 2027E (segment build)"),
                     ("lfl_p1", "Norway like-for-like +1pp a year from 2027E (segment build)"),
                     ("gm_m05", "Gross margin -0.5pp, both segments, every year from 2027E (segment build)"),
                     ("gm_p05", "Gross margin +0.5pp, both segments, every year from 2027E (segment build)"),
                     ("opex_p1", "Opex +1 % in every year from 2027E, both segments (segment build)"),
                     ("oob_target", "ÖoB at the target a year late: SEK 5bn sales, 5 % EBIT in 2029 (Norway base)"),
                     ("oob_bear", "ÖoB fails: losses to 2028, closed in 2029 with ~NOK 1.3bn exit costs (Norway base)"),
                     ("bear", "Bear story: Norway LFL 1 %, net 1 opening a year, gross margin -0.5pp; ÖoB closed in 2029"),
                     ("bull", "Bull story: Norway LFL 3.5 %, five openings a year; ÖoB SEK 5bn / 5 % in 2029")):
        run(tag, {ROWKEY[k]: v for k, v in E.WHATIF_STORY[key].items()}, note=f"replica {E.WHATIF_EXPECT[key]:.2f}")
    b = E._B
    rev = b["rev"]
    n_cogs = [nr - ng for nr, ng in zip(b["n"]["rev"], b["n"]["gp"])]
    s_cogs = [sr - sg for sr, sg in zip(b["s"]["rev"], b["s"]["gp"])]
    k_ = E.FX_SHARE * 0.05 * (1 - E.FX_PASS)
    one = lambda vals, dx: [x + (dx if i == 1 else 0) for i, x in enumerate(vals)]
    run("NOK 5 % stronger vs USD/EUR on Norway's purchasing in 2027E (half passed on)", {"b_cogs": one(B["cogs"], -k_ * n_cogs[1] / rev[1])})
    run("NOK 5 % weaker vs USD/EUR on Norway's purchasing in 2027E (half passed on)", {"b_cogs": one(B["cogs"], k_ * n_cogs[1] / rev[1])})
    run("SEK 5 % weaker vs USD/EUR on ÖoB's purchasing in 2027E (half passed on)", {"b_cogs": one(B["cogs"], k_ * s_cogs[1] / rev[1])})
    run("SEK 5 % stronger vs USD/EUR on ÖoB's purchasing in 2027E (half passed on)", {"b_cogs": one(B["cogs"], -k_ * s_cogs[1] / rev[1])})
    w = ws("WACC").Range(C("WACC", "wacc")).Value
    run(f"WACC +1pp ({(w + 0.01) * 100:.1f} %)", cells=[("WACC", "wacc_ovr", round(w + 0.01, 4))])
    run(f"WACC -1pp ({(w - 0.01) * 100:.1f} %)", cells=[("WACC", "wacc_ovr", round(w - 0.01, 4))])
    run(f"Risk-free rate at its 3-month average ({E.RF_3M_AVG * 100:.2f} %)", cells=[("WACC", "rf", E.RF_3M_AVG)])
    run("Size premium 0.75 % (the Elkem case's practice)", cells=[("WACC", "size", 0.0075)])
    run("Size premium 1.0 % (the SATS case's practice)", cells=[("WACC", "size", 0.010)])
    run("Payout 50 % (bottom of the policy)", {"b_payout": [0.50] * 8})
    run("Payout 70 % (what was paid for 2024-2025)", {"b_payout": [0.70] * 8})
    run("No net openings in Norway after 2026E", {"b_net_a": B["netA"][:1] + [0] * 7})
    run("Five net openings a year in Norway (the guidance)", {"b_net_a": B["netA"][:1] + [5] * 7})
    run("Terminal growth 1.0 %", cells=[("Drivers", "tg_in", 0.010)])
    run("Terminal growth 3.0 %", cells=[("Drivers", "tg_in", 0.030)])
    run("RONIC = WACC (growth creates no value in the terminal value)", cells=[("Drivers", "ronic_in", round(w, 4))])
    run("Without the Q4 2026E cash flow in the EV bridge (30 Sep 2026 net debt only)", cells=[("Inputs", "other_adj", 0.0)])
    run("100 % DCF (no peer weight)", cells=[("Inputs", "w_dcf", 1.0)])
    wb.Close(False)
finally:
    xl.Quit()
json.dump(res, open(OUT, "w", encoding="utf8"), indent=1, default=str, ensure_ascii=False)
print("saved", OUT)
