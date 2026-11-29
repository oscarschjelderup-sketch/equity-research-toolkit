"""The Borr Drilling case (examples/BORR): the history balances, the workbook builds with the committed layout and passes its own
checks, 2026E is nine months reported plus the guided Q4 2026E, the rig-by-rig build reproduces the workbook, the debt schedule and the
covenant tests behave, the equity is floored at zero, the what-if file was written for this case, and the report builds in USD without
labels left from other cases. Excel steps (finalise, stress, what-if) run locally – see model_builder/README.md."""
import json
import os
import subprocess
import sys
from pathlib import Path

import openpyxl
import pytest

ROOT = Path(__file__).resolve().parents[1]
MB, DB = ROOT / "model_builder", ROOT / "deck_builder"
XLSX = ROOT / "examples" / "BORR" / "Borr_Drilling_DCF_Model.xlsx"
MAP = MB / "model_map_borr.json"


@pytest.fixture(scope="module")
def E():
    sys.path.insert(0, str(MB))
    os.environ["EQR_CASE"] = "borr_data"
    import borr_data
    yield borr_data
    sys.path.remove(str(MB))


@pytest.fixture(scope="module")
def wb():
    return openpyxl.load_workbook(XLSX, data_only=True), json.loads(MAP.read_text(encoding="utf8"))


def row(wb, key, sheet="Model", cols="LMNOPQRS"):
    book, reg = wb
    r = reg["rows"][f"{sheet}|{key}"]
    return [book[sheet][f"{c}{r}"].value for c in cols]


def cell(wb, key):
    book, reg = wb
    sheet = key.split("|")[0]
    return book[sheet][reg["cells"][key]].value


def test_history_balances(E):
    d = E.simulate()
    assert len(d["rev"]) == 7 and d["rev"][-1] == pytest.approx(1020.8, abs=0.1)


def test_workbook_builds_with_the_committed_layout(tmp_path):
    out, cell_map = tmp_path / "model.xlsx", tmp_path / "map.json"
    res = subprocess.run([sys.executable, "build_model.py", str(out)], cwd=MB, capture_output=True, text=True,
                         env={**os.environ, "EQR_CASE": "borr_data", "EQR_MAP": str(cell_map)})
    assert res.returncode == 0, res.stdout + res.stderr
    assert json.loads(cell_map.read_text(encoding="utf8")) == json.loads(MAP.read_text(encoding="utf8"))


def test_committed_workbook_passes_its_checks_in_usd(E, wb):
    assert str(cell(wb, "Checks|master")).startswith(("ALL CHECKS OK", "OK"))
    assert cell(wb, "Inputs|currency") == "USD" and cell(wb, "Inputs|unit") == "USDm"
    assert cell(wb, "DCF|dcf_ps") == pytest.approx(E.value("base")["ps"], abs=0.01)
    assert cell(wb, "DCF|rating") in ("BUY", "HOLD", "SELL")


def test_2026e_is_nine_months_plus_the_guided_q4(E, wb):
    """Lesson from the earlier reviews: the first forecast year = Q1-Q3 reported + Q4E; Q4E Adjusted EBITDA = the guidance (Q3's 78.9)."""
    assert E.Q4E["ebitda"] == 78.9
    assert row(wb, "is_rev")[0] == pytest.approx(E.G9["rev"] + E.Q4E["rev"], abs=0.5)
    assert row(wb, "ebitda")[0] == pytest.approx(E.G9["ebitda"] + E.Q4E["ebitda"], abs=0.5)
    assert row(wb, "np")[0] == pytest.approx(E.FY26["net"], abs=0.5)


def test_rig_build_reproduces_the_workbook(E, wb):
    v = E.value("base")
    assert row(wb, "fcff", "DCF") == pytest.approx(v["wp"]["fcff"], abs=0.5)
    assert row(wb, "is_rev") == pytest.approx(v["b"]["rev"], abs=0.5)
    assert row(wb, "nibd") == pytest.approx(v["wp"]["nibd"], abs=0.5)


def test_fleet_and_guidance(E):
    names = [r[0] for r in E.FLEET]
    assert len(names) == 28 and "Prospector 5" not in names          # lost 24 Oct 2026: out of the fleet, the backlog and the book value
    assert E.FIRM27 == 4583
    assert E.GUIDE["ebitda_base"] == pytest.approx(E.FY26["ebitda"], abs=0.1)      # the base takes the guidance (the build was above it)
    assert E.GUIDE["ebitda_evidence"] > E.GUIDE["ebitda_base"]


def test_debt_schedule_and_covenants(E):
    rows = E._debt(E._build("base"), "base")
    assert rows[1]["amort"] == pytest.approx(27.5 + 23.375, abs=0.01)           # first amortisation Jul 2027
    assert rows[2]["amort"] == pytest.approx(2 * (27.5 + 23.375), abs=0.01) and rows[2]["repay"] == pytest.approx(44.2)
    assert rows[1]["insurance"] == pytest.approx(E.P5["expected"])
    assert rows[1]["icr"] >= rows[1]["icr_min"]                                # the base case passes the relaxed interest cover
    bear = E._debt(E._build("bear"), "bear")
    assert bear[1]["equity_raise"] > 0 and bear[1]["new_shares"] == pytest.approx(200 / E.BEAR_RAISE_PRICE, rel=1e-6)   # priced at the bear's own value


def test_equity_is_floored_at_zero(E, wb):
    vb = E.value("bear", raise_=False)
    assert vb["ps_raw"] < 0 and vb["ps"] == 0.0                                 # the liquidation floor …
    assert 0 < E.SCENARIO_VALUES["bear"]["value"] < E.SCENARIO_VALUES["base"]["value"]   # … the bear is valued as an option above it
    assert all(n[5]["ps"] >= 0 for n in E.NAV)


def test_target_on_the_distribution(E, wb):
    """Review 1: 70 % probability-weighted DCF + 30 % jack-up peers on LTM EBITDA, rolled at Ke; scenarios symmetric around the base."""
    assert cell(wb, "DCF|tp") == pytest.approx(E.TP, abs=0.01) and cell(wb, "DCF|rating") == E.RATING
    assert E.PW == pytest.approx(0.25 * E.SCENARIO_PS["bear"] + 0.5 * E.SCENARIO_PS["base"] + 0.25 * E.SCENARIO_PS["bull"])
    for i in range(7):                                                          # the bear works fewer open days than the base in every year
        assert E.SCN["bear"]["u_open"][i] < E.SCN["base"]["u_open"][i] < E.SCN["bull"]["u_open"][i]
    assert E.SCENARIO_VALUES["bull"]["value"] < E.value("bull")["ps"]           # the bull carries the convert and option dilution
    assert E.WACC_INPUTS["tax_shield"] == 0 and E.WACC_INPUTS["specific"] == 0.0


def test_whatif_file_is_written_for_this_case():
    wi = json.loads((MB / "whatif_runs_borr.json").read_text(encoding="utf8"))
    text = " ".join(wi).lower()
    for word in ("club", "member", "store", "like-for-like", "öob"):
        assert word not in text, word
    for need in ("Day rate on open days -10", "Day rate on open days +10", "Utilisation of open days -5pp", "Utilisation of open days +5pp",
                 "Opex USD 65k", "Opex USD 80k", "Prospector 5 claim at zero", "Prospector 5 claim at its expected", "Prospector 5 claim paid in full",
                 "USD 200m equity raise", "Terminal value = the fleet at", "WACC +1pp", "WACC -1pp", "Interest rate +1pp", "No Aramco award",
                 "Bear story", "Bull story", "Specific risk premium 1.0", "Debt tax shield", "2027 open-day utilisation at the contract evidence"):
        assert any(t.startswith(need) for t in wi), need
    for t, v in wi.items():                                                    # Excel and the Python replica agree
        if v.get("replica") is not None:
            assert v["dcf"] == pytest.approx(max(0.0, v["replica"]), abs=0.02), t


def test_kill_list_is_dated(E):
    assert len(E.KILL_TEXT) >= 5 and all("20" in t for t in E.KILL_TEXT)
    sys.path.insert(0, str(DB / "report"))
    try:
        from rb_data import kill_list_of
    finally:
        sys.path.remove(str(DB / "report"))
    kl = kill_list_of(E, "borr_data", "2026-11-29")
    assert kl["text"] == E.KILL_TEXT and len(kl["model"]) == len(E.KILL)


def test_report_builds_in_usd(tmp_path, E):
    args = [sys.executable, "build_report.py", "--model", str(XLSX), "--map", str(MAP), "--out-dir", str(tmp_path), "--skip-gate", "--html-only",
            "--date", "2026-11-29", "--no-publish"]
    res = subprocess.run(args, cwd=DB, env={**os.environ, "EQR_CASE": "borr_data", "PYTHONIOENCODING": "utf-8"}, capture_output=True, text=True)
    assert res.returncode == 0, res.stdout + res.stderr
    html = next(tmp_path.glob("*_2026-11-29.html")).read_text(encoding="utf-8")
    assert "Borr Drilling Limited" in html and "Q4 2026 preview" in html and "USD" in html
    assert "NOK 40.42" in html                                                  # the Oslo memo stays in kroner ([[NOK]])
    for left_over in ("USD/USD", "like-for-like", "Members ('000)", "ARPM", "Clubs", "tonnes", "ÖoB", "EBITDA after leases"):
        assert left_over not in html, left_over
