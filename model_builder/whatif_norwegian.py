"""What-if runs for the Norwegian Air Shuttle case: change one input at a time in Excel and record value, target and rating (nothing is saved).

Windows with Excel. Written for this case: jet fuel, USD/NOK, unit revenue, unit cost ex fuel, capacity, the NLTG deal (with / without),
NLTG's margin, the WACC and its inputs, the terminal margin, RONIC, fleet financing (all owned / all sale-and-leaseback), fuel pass-through and
the full bear and bull story paths from norwegian_data (the unit build). Each story run writes the build's full driver paths into Drivers; the
Python replica's value is recorded beside it (`replica`) so the Excel run can be checked. Model/map from EQR_MODEL / EQR_MAP; output EQR_WHATIF
(default whatif_runs_norwegian.json)."""
import json
import os

import win32com.client as w32

import norwegian_data as N

MB = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(MB, os.environ.get("EQR_MODEL", "norwegian_final.xlsx"))
OUT = os.path.join(MB, os.environ.get("EQR_WHATIF", "whatif_runs_norwegian.json"))
reg = json.load(open(os.path.join(MB, os.environ.get("EQR_MAP", "model_map_norwegian.json")), encoding="utf8"))
C = lambda sheet, key: reg["cells"][f"{sheet}|{key}"]
R = lambda sheet, key: reg["rows"][f"{sheet}|{key}"]
COLS = "LMNOPQRS"
ROWKEY = dict(volA="b_vol_a", priceA="b_px_a", volB="b_vol_b", priceB="b_px_b", priceC="b_px_c", cogs="b_cogs", pers_var="b_pers_var",
              oth_var="b_oth_var", lease="b_lease", da="b_da", mcapex="b_mcapex", nwc="b_nwc", tax="b_tax", lease_int="b_lint")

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
                 m30=g("ebit_adj_m", "P"), m33=g("ebit_adj_m", "S"), eps26=g("eps", "L"), eps27=g("eps", "M"), eps28=g("eps", "N"),
                 status=ws("Checks").Range(C("Checks", "master")).Value, note=note)
        res[tag] = v
        print(f"{tag[:80]:80s} DCF {v['dcf']:6.2f}  TP {v['tp']:4.0f} {v['rating']:4s}  EPS27 {v['eps27']:5.2f}  m2033 {v['m33']:.1%}  {str(v['status'])[:20]}  {note}")

    def getrow(key):
        r = R("Drivers", key)
        return [ws("Drivers").Range(f"{c}{r}").Value for c in COLS]

    def setrow(key, vals):
        r = R("Drivers", key)
        for c, v in zip(COLS, vals):
            ws("Drivers").Range(f"{c}{r}").Value = v

    def run(tag, rows=None, cells=None, note="", mrows=None):
        undo_r, undo_c = [], []
        for key, vals in (mrows or {}).items():                      # Model-sheet input rows (the special items of the stand-alone fork)
            r = R("Model", key)
            for c, v in zip(COLS, vals):
                rng = model.Range(f"{c}{r}")
                undo_c.append((rng, rng.Formula))
                rng.Value = v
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

    def story(tag, key, deal=True):
        drv = N.WHATIF_STORY[key]
        rows = {ROWKEY[k]: drv[k] for k in ROWKEY}
        cells = [("Inputs", "seg_entry_c", round(drv["entry"], 1) if deal else 0.0)]
        mk = N._mk(deal)
        oa = N._other_adj(N._wb_forecast(drv, mk, entry=drv["entry"])["fcff"][0], deal)[0]
        cells.append(("Inputs", "other_adj", round(oa, 1)))
        if not deal:
            cells += [("Inputs", "dilutive", 0.0), ("Inputs", "acq_fc1", 0.0), ("Inputs", "eq_issue", 0.0), ("Inputs", "shares_issue_ye1", 0.0)]
        run(tag, rows, cells, note=f"replica {N.WHATIF_EXPECT[key]:.2f}", mrows={"special": drv["special"]})

    snap("Base case", note=f"replica {N.VALUE['with_deal']:.2f}")
    B = {k: getrow(ROWKEY[k]) for k in ROWKEY}
    b = N._B
    rev = b["rev"]
    yrs = range(1, 8)

    # ---- fuel and currency (2027E onwards; fares unchanged unless stated)
    mkt = [0.0] + [(1 - (N.HEDGE_27["n_share"] if i == 1 else 0.0)) * b["p"]["jet"][2027 + i - 1] * N.USDNOK * (b["n"]["kt"][i] + b["w"]["fuel"][i] / b["n"]["fuel_t"][i] * 1000) / 1000
                   for i in yrs]
    jet_d = lambda s: [x + (s * m / r if i else 0.0) for i, (x, m, r) in enumerate(zip(B["cogs"], mkt, rev))]
    run("Jet fuel +10 % from 2027E (cost only, fares never respond – permanent incl. the terminal)", {"b_cogs": jet_d(0.10)}, note=f"market fuel 2027E NOK {mkt[1]:.0f}m")
    run("Jet fuel -10 % from 2027E (cost only, fares never respond – permanent incl. the terminal)", {"b_cogs": jet_d(-0.10)})
    usd_l = [x * (1.05 if i else 1.0) for i, x in enumerate(B["lease"])]
    a_lease = [x / r for x, r in zip(b["a_lease"], rev)]
    run("USD/NOK +5 % from 2027E (fuel, aircraft leases and aircraft capex in USD)",
        {"b_cogs": jet_d(0.05), "b_lease": [x + (0.05 * al if i else 0.0) for i, (x, al) in enumerate(zip(B["lease"], a_lease))],
         "b_mcapex": [x + (0.05 * (N.FLEET["capex"][i] - N.OWN_DA_26 * 1.02 ** i) / rev[i] if i else 0.0) for i, x in enumerate(B["mcapex"])]})
    run("USD/NOK -5 % from 2027E (fuel, aircraft leases and aircraft capex in USD)",
        {"b_cogs": jet_d(-0.05), "b_lease": [x - (0.05 * al if i else 0.0) for i, (x, al) in enumerate(zip(B["lease"], a_lease))],
         "b_mcapex": [x - (0.05 * (N.FLEET["capex"][i] - N.OWN_DA_26 * 1.02 ** i) / rev[i] if i else 0.0) for i, x in enumerate(B["mcapex"])]})
    # ---- unit revenue and unit cost (airline, level change from 2027E)
    one = lambda vals, dx: [x + (dx if i == 1 else 0.0) for i, x in enumerate(vals)]
    # unit revenue: the workbook holds costs as shares of revenue, so the shares are scaled back – costs per ASK stay as in the base case
    air = [(b["a_rev"][i] - b["elim"][i]) / rev[i] for i in range(8)]                 # airline share of group revenue (Norwegian + Widerøe)

    def fares(dx):
        k = [1.0] + [1.0 / (1 + dx * air[i]) for i in range(1, 8)]
        rows = {"b_px_a": one(B["priceA"], dx), "b_px_b": one(B["priceB"], dx)}
        for key in ("cogs", "pers_var", "oth_var", "lease", "da", "mcapex", "nwc"):
            rows[ROWKEY[key]] = [x * kk for x, kk in zip(B[key], k)]
        return rows
    run("Unit revenue +2 % (Norwegian and Widerøe, from 2027E; costs per ASK unchanged)", fares(0.02))
    run("Unit revenue -2 % (Norwegian and Widerøe, from 2027E; costs per ASK unchanged)", fares(-0.02))
    a_na = [(b["n"]["na"][i] + b["w"]["cost_xf"][i]) / rev[i] for i in range(8)]
    cask = lambda s: {"b_oth_var": [x + (s * na if i else 0.0) for i, (x, na) in enumerate(zip(B["oth_var"], a_na))]}
    run("CASK ex fuel +2 % (airline non-aircraft costs, from 2027E)", cask(0.02))
    run("CASK ex fuel -2 % (airline non-aircraft costs, from 2027E)", cask(-0.02))
    run("Capacity growth +2pp a year 2027E-2029E (Norwegian; unit revenue and unit costs unchanged)",
        {"b_vol_a": [x + (0.02 if 1 <= i <= 3 else 0.0) for i, x in enumerate(B["volA"])]})
    run("Capacity growth -2pp a year 2027E-2029E (Norwegian; unit revenue and unit costs unchanged)",
        {"b_vol_a": [x - (0.02 if 1 <= i <= 3 else 0.0) for i, x in enumerate(B["volA"])]})
    # ---- the deal fork and NLTG
    story("No deal: Norwegian stand-alone (no NLTG, no 300m shares, no cash leg)", "standalone", deal=False)
    story("NLTG EBITA margin +1pp (5.5 % flat)", "nltg_m_up")
    story("NLTG EBITA margin -1pp (3.5 % flat)", "nltg_m_dn")
    story("NLTG integration cost SEK 170m in 2027E (EST; the company gives no figure)", "nltg_integr")
    story("NLTG 2027E margin 3.5 % (the Middle East / fuel hit lingers one year; the company gives no figure)", "nltg_2027dn")
    oa0 = ws("Inputs").Range(C("Inputs", "other_adj")).Value
    run("NLTG's deferred tax asset (SEK 578m, SGAAP) valued in the bridge", cells=[("Inputs", "other_adj", round(oa0 + N.NLTG_DTA["pv"], 1))],
        note=f"PV {N.NLTG_DTA['pv']:.0f}")
    px_c = [x for x in B["priceC"]]
    run("NLTG consideration shares valued at NOK 17 (top of the no-extra-share range) – value per share",
        cells=[("Inputs", "eq_issue", round(300 * 17.0, 1)), ("Inputs", "acq_fc1", round(N.DEAL["acq"] + 300 * (17.0 - N.DEAL["price"]), 1))],
        note="book entries only; per-share value unchanged unless cash moves")
    # ---- cost of capital and terminal value
    w = ws("WACC").Range(C("WACC", "wacc")).Value
    run(f"WACC +1pp ({(w + 0.01) * 100:.1f} %)", cells=[("WACC", "wacc_ovr", round(w + 0.01, 4))])
    run(f"WACC -1pp ({(w - 0.01) * 100:.1f} %)", cells=[("WACC", "wacc_ovr", round(w - 0.01, 4))])
    for lab, inp in (("rf = 3-month average 4.46 %", dict(N.WACC_INPUTS, rf=0.0446)), ("target D/V 10 %", dict(N.WACC_INPUTS, target_dv=0.10)),
                     ("target D/V 30 %", dict(N.WACC_INPUTS, target_dv=0.30)), ("size premium 1 % (not the house table)", dict(N.WACC_INPUTS, size=0.01))):
        ww = N._wacc(inp)[0]
        run(f"WACC with {lab} ({ww * 100:.2f} %)", cells=[("WACC", "wacc_ovr", round(ww, 5))])
    bmean = __import__("statistics").mean([(0.67 * pz[10] + 0.33) / (1 + 0.78 * (pz[11] + N.PEER_LEASE_E[pz[0]])) for pz in N.PEERS])
    lb = N.LEASE_BETA
    ke_m = N.WACC_INPUTS["rf"] + bmean * (1 + 0.78 * lb["le"]) * (1 + 0.78 * 0.25) * 0.05
    wm = 0.8 * ke_m + 0.2 * (N.WACC_INPUTS["rf"] + 0.02) * 0.78
    run(f"WACC with the peers' MEAN asset beta incl. leases {bmean:.2f} ({wm * 100:.2f} %)", cells=[("WACC", "wacc_ovr", round(wm, 5))])
    w0 = N._wacc(dict(N.WACC_INPUTS, specific=0.0))[0]
    run(f"WACC without the lease-intensity adjustment (the first edition's {w0 * 100:.2f} %)", cells=[("WACC", "wacc_ovr", round(w0, 5))])
    story("Terminal airline EBIT margin 6.5 % (IFRS 16; base 5.5 % – long-run unit revenue set for it)", "term_up")
    story("Terminal airline EBIT margin 5.0 % (IFRS 16; base 5.5 % – long-run unit revenue set for it)", "term_dn")
    run("RONIC 1.5 x WACC (excess return on new capital in perpetuity)", cells=[("Drivers", "ronic_in", round(1.5 * w, 4))])
    run("Terminal growth 1.0 %", cells=[("Drivers", "tg_in", 0.010)])
    run("Terminal growth 3.0 %", cells=[("Drivers", "tg_in", 0.030)])
    # ---- fleet financing and the lease basis
    story("Fleet: all remaining MAX deliveries owned (capex), fares as base", "all_owned")
    story("Fleet: all remaining MAX deliveries sale-and-leaseback (rent), fares as base", "all_slb")
    # ---- pass-through and stories
    story("Fuel pass-through 100 % in the same year (base: 50 % in the year, 50 % the year after)", "pass_full")
    story("Fuel pass-through 50 %, the rest never (half of every fuel change kept for good)", "pass_none")
    story("Jet +10 % in 2027E-2030E only, fares follow as in the base (the build)", "jet10_2730")
    story("Jet +10 % in every year incl. the terminal, fares follow as in the base (the build)", "jet10_perm")
    story("Jet 2027E +USD 90/t (a European premium over the Gulf Coast index)", "jet_eu27")
    story("Bear story: jet held at today's USD 1 127/t, 80 % pass-through with a lag, fares -1 % real 2027-28, capacity +5 % for three years, NLTG 3.5 %", "bear")
    story("Bull story: jet falls faster than fares (75 % passed back), Program X, NLTG +2pp (6.5 %)", "bull")
    # ---- the EV bridge
    oa = ws("Inputs").Range(C("Inputs", "other_adj")).Value
    run("Without the tax-loss value in the EV bridge", cells=[("Inputs", "other_adj", round(oa - N.TAXLOSS["pv"], 1))], note=f"tax losses {N.TAXLOSS['pv']:.0f}")
    run("Without the Q4 2026E cash flow in the EV bridge (30 Sep 2026 net cash only)", cells=[("Inputs", "other_adj", round(oa - N.Q4_CASH_ADJ, 1))])
    run("100 % DCF (no peer weight)", cells=[("Inputs", "w_dcf", 1.0)])
    run("Peer value on 2026E multiples (peer year 1: earnings without NLTG on the post-deal share count)", cells=[("Inputs", "peer_year", 1)])
    wb.Close(False)
finally:
    xl.Quit()
json.dump(res, open(OUT, "w", encoding="utf8"), indent=1, default=str, ensure_ascii=False)
print("saved", OUT)
