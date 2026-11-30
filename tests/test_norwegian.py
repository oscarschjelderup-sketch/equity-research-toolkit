"""The Norwegian Air Shuttle case (examples/NAS): the history balances, the workbook builds with the committed layout and passes its own
checks, 2026E is nine months reported plus the explicit Q4 2026E in every scenario, the unit build reproduces the workbook (stand-alone and
with the NLTG deal), the fuel deck is anchored on the dated futures curve, the what-if file was written for this case, the kill list is
dated, and the report builds with the model's Q4 in the preview. Excel steps (finalise, stress, what-if) run locally – see
model_builder/README.md."""
import json
import os
import subprocess
import sys
from pathlib import Path

import openpyxl
import pytest

ROOT = Path(__file__).resolve().parents[1]
MB, DB = ROOT / "model_builder", ROOT / "deck_builder"
XLSX = ROOT / "examples" / "NAS" / "Norwegian_Air_Shuttle_DCF_Model.xlsx"
MAP = MB / "model_map_norwegian.json"


@pytest.fixture(scope="module")
def N():
    sys.path.insert(0, str(MB))
    os.environ["EQR_CASE"] = "norwegian_data"
    import norwegian_data
    yield norwegian_data
    sys.path.remove(str(MB))


@pytest.fixture(scope="module")
def wb():
    return openpyxl.load_workbook(XLSX, data_only=True), json.loads(MAP.read_text(encoding="utf8"))


def row(wb, key, sheet="Model", cols="LMNOPQRS"):
    book, reg = wb
    r = reg["rows"][f"{sheet}|{key}"]
    return [book[sheet][f"{c}{r}"].value for c in cols]


def test_history_balances_and_ties_to_reported_ebit(N):
    d = N.simulate()
    assert d["rev"][3:] == pytest.approx([18869.3, 25539.3, 35316.0, 37646.0], abs=0.1)
    assert d["rev"][:3] == [None, None, None]                                  # 2019-2021 are not history for this case (reconstruction)
    assert N.EBIT_UND[2025] == pytest.approx(3732.0 - 858.0 - 409.0)            # underlying 2025 = reported less the gains and FX


def test_workbook_builds_with_the_committed_layout(tmp_path):
    out, cell_map = tmp_path / "model.xlsx", tmp_path / "map.json"
    res = subprocess.run([sys.executable, "build_model.py", str(out)], cwd=MB, capture_output=True, text=True,
                         env={**os.environ, "EQR_CASE": "norwegian_data", "EQR_MAP": str(cell_map)})
    assert res.returncode == 0, res.stdout + res.stderr
    assert json.loads(cell_map.read_text(encoding="utf8")) == json.loads(MAP.read_text(encoding="utf8"))


def test_committed_workbook_passes_its_checks_and_matches_the_replica(wb, N):
    book, reg = wb
    c = reg["cells"]
    assert str(book["Checks"][c["Checks|master"]].value).startswith(("ALL CHECKS OK", "OK"))
    assert book["DCF"][c["DCF|dcf_ps"]].value == pytest.approx(N.VALUE["with_deal"], abs=0.02)
    assert row(wb, "fcff", "DCF") == pytest.approx(N._wb_forecast(N.BASE)["fcff"], abs=0.5)
    assert row(wb, "nibd") == pytest.approx(N.PNL["nibd"], abs=0.5)


def test_2026e_is_nine_months_plus_the_explicit_q4(N, wb):
    rev, ebit, np_ = row(wb, "is_rev")[0], row(wb, "ebit")[0], row(wb, "np")[0]
    assert rev == pytest.approx(N.G9["rev"] + N.Q4E["rev"], abs=0.5)
    assert ebit == pytest.approx(N.G9["ebit"] + N.Q4E["ebit"], abs=0.5)
    assert np_ == pytest.approx(N.G9["np"] + N.Q4E["np"], abs=2.0)
    assert row(wb, "eps")[0] == pytest.approx(N.FY26["np"] / N.SHARES, abs=0.01)   # 2026E EPS on today's shares; the 300m count from 2027E
    for k in ("bear", "bull"):                                                     # the scenario switch starts in 2027E
        assert N.STORY[k]["priceA"][0] == N.BASE["priceA"][0] and N.STORY[k]["cogs"][0] == N.BASE["cogs"][0]


def test_year_end_net_debt_rolls_from_30_september(N):
    b = N.Q4_BRIDGE
    assert b["nibd_q3"] == pytest.approx(-6551.0, abs=0.5)
    assert N.PNL["nibd"][0] == pytest.approx(b["nibd_ye"], abs=0.5)                # no plug between the bridge and the workbook
    assert b["deal"] == pytest.approx(N.DEAL["cash_nok"] - N.DEAL["net_cash_acq"])


def test_review_fixes(N):
    """Review 30 Nov: NLTG at its LTM margin; leases capitalised as the cross-check (owning vs leasing within a narrow range on that basis); the
    terminal margin earned (no forcing), central 5.5 %; the hedge-cover kill criterion is not met at publication."""
    assert N.SCN["base"]["nltg_m"] == [0.045] * 7
    b = N._B
    assert b["a_ebit"][7] / b["a_rev"][7] == pytest.approx(N.TERM_CENTRAL, abs=0.001)
    bear = N._build("bear")
    assert bear["a_ebit"][7] / bear["a_rev"][7] < N.TERM_CENTRAL                  # the bear lands lower through fuel, fares and capacity
    assert abs(N.CAP["owned"]["ps"] - N.CAP["slb"]["ps"]) < 2.0                  # financing-neutral on the capitalised basis
    assert N.DEAL_TABLE["neutral_ps"] == pytest.approx((N.VALUE["standalone"] * N.SHARES + N.DEAL["acq"] - N.DEAL["nibd_add"]) / (N.SHARES + 300), abs=1e-6)
    assert N.WACC_INPUTS["specific"] == pytest.approx(N.LEASE_BETA["specific"], abs=1e-5)
    assert "1 250" in N.KILL_TEXT[2] and "1 127" in N.KILL_TEXT[2]              # re-set above today's level


def test_deal_fork_and_fuel_deck(N):
    assert N.VALUE["deal_ps"] == pytest.approx(N.VALUE["with_deal"] - N.VALUE["standalone"])
    assert N.WHATIF_EXPECT["standalone"] == pytest.approx(N.VALUE["standalone"], abs=0.01)
    # the jet path: the futures strip plus a crack that starts at today's level and normalises
    assert N.JET_BASE[2027] == pytest.approx((N.BRENT_Y[2027] + N.JET_CRACK[2027]) * N.BBL_T)
    assert N.JET_CRACK[2027] < N.CRACK_SPOT and N.JET_CRACK[2031] == N.CRACK_NORMAL
    assert abs(N.META["commodity_deck"]["model"] / N.META["commodity_deck"]["forward"] - 1) < 0.10
    assert N.STORY_VALUE["bear"] < N.STORY_VALUE["base"] < N.STORY_VALUE["bull"]
    assert sum(N.PROB.values()) == pytest.approx(1.0)


def test_whatif_file_is_written_for_this_case():
    wi = json.loads((MB / "whatif_runs_norwegian.json").read_text(encoding="utf8"))
    text = " ".join(wi).lower()
    for word in ("club", "member", "store", "tonnes of silicon", "öob"):
        assert word not in text, word
    for need in ("Jet fuel +10 %", "Jet fuel -10 %", "USD/NOK +5 %", "USD/NOK -5 %", "Unit revenue +2 %", "Unit revenue -2 %", "CASK ex fuel +2 %",
                 "CASK ex fuel -2 %", "Capacity growth +2pp", "Capacity growth -2pp", "No deal", "NLTG EBITA margin +1pp", "NLTG EBITA margin -1pp",
                 "WACC +1pp", "WACC -1pp", "Terminal airline EBIT margin 6.5", "Terminal airline EBIT margin 5.0", "RONIC",
                 "Jet +10 % in 2027E-2030E only", "Jet +10 % in every year", "NLTG integration cost", "WACC without the lease-intensity", "Fleet: all remaining MAX deliveries owned",
                 "Fleet: all remaining MAX deliveries sale-and-leaseback", "Bear story", "Bull story"):
        assert any(t.startswith(need) for t in wi), need
    # every story run agrees with the Python replica
    for t, v in wi.items():
        if isinstance(v, dict) and str(v.get("note", "")).startswith("replica "):
            assert v["dcf"] == pytest.approx(float(v["note"].split()[1]), abs=0.05), t


def test_kill_list_is_dated_and_not_breached_at_publication(N):
    assert len(N.KILL_TEXT) >= 5 and all("20" in t for t in N.KILL_TEXT)
    sys.path.insert(0, str(DB / "report"))
    try:
        from rb_data import kill_list_of
    finally:
        sys.path.remove(str(DB / "report"))
    kl = kill_list_of(N, "norwegian_data", "2026-11-29")
    assert kl["text"] == N.KILL_TEXT and len(kl["model"]) == len(N.KILL)
    m = [x["ebit_adj"] / x["rev"] for x in [dict(ebit_adj=a, rev=r) for a, r in zip(N.PNL["ebit_adj"], N.PNL["rev"])]]
    assert min(m) > N.KILL[0][3]                                                   # the base case does not breach its own margin criterion


def test_report_builds_with_the_model_q4_in_the_preview(tmp_path, N):
    args = [sys.executable, "build_report.py", "--model", str(XLSX), "--map", str(MAP), "--out-dir", str(tmp_path), "--skip-gate", "--html-only",
            "--draft", "--date", "2026-11-29", "--no-publish"]                    # the case gate fails (DCF within 10 % of the price): a labelled draft
    res = subprocess.run(args, cwd=DB, env={**os.environ, "EQR_CASE": "norwegian_data", "PYTHONIOENCODING": "utf-8"}, capture_output=True, text=True)
    assert res.returncode == 0, res.stdout + res.stderr
    html = next(tmp_path.glob("*_2026-11-29.html")).read_text(encoding="utf-8")
    assert "Norwegian Air Shuttle ASA" in html and "Q4 2026 preview" in html
    assert "less the reported Q1-Q3 2026" in html
    assert ("Build gate FAILED" in html) or ("Build gate skipped" in html)       # the file says which
    for left_over in ("Members ('000)", "ARPM", "Clubs", "new locations", "like-for-like volume", "ÖoB", "tonnes of"):
        assert left_over not in html, left_over
