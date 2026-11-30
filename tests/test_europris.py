"""The Europris case (examples/EPR): the history balances, the workbook builds with the committed layout and passes its own
checks, 2026E is nine months reported plus the explicit Q4 2026E, the segment build reproduces the workbook (so the sum of the
parts adds up to the DCF), the what-if file was written for this case, and the report builds with the Q4 preview equal to the
model's quarter. Excel steps (finalise, stress, what-if) run locally – see model_builder/README.md."""
import json
import os
import subprocess
import sys
from pathlib import Path

import openpyxl
import pytest

ROOT = Path(__file__).resolve().parents[1]
MB, DB = ROOT / "model_builder", ROOT / "deck_builder"
XLSX = ROOT / "examples" / "EPR" / "Europris_ASA_DCF_Model.xlsx"
MAP = MB / "model_map_europris.json"
DCF_PS, TP = 88.89, 96          # reviewed edition, 29 Nov 2026 (first build: 100.08 / 107)


@pytest.fixture(scope="module")
def E():
    sys.path.insert(0, str(MB))
    os.environ["EQR_CASE"] = "europris_data"
    import europris_data
    yield europris_data
    sys.path.remove(str(MB))


@pytest.fixture(scope="module")
def wb():
    return openpyxl.load_workbook(XLSX, data_only=True), json.loads(MAP.read_text(encoding="utf8"))


def row(wb, key, sheet="Model", cols="LMNOPQRS"):
    book, reg = wb
    r = reg["rows"][f"{sheet}|{key}"]
    return [book[sheet][f"{c}{r}"].value for c in cols]


def test_history_balances(E):
    d = E.simulate()
    assert len(d["rev"]) == 7 and d["rev"][-1] == pytest.approx(14878.5, abs=0.1)


def test_workbook_builds_with_the_committed_layout(tmp_path):
    out, cell_map = tmp_path / "model.xlsx", tmp_path / "map.json"
    res = subprocess.run([sys.executable, "build_model.py", str(out)], cwd=MB, capture_output=True, text=True,
                         env={**os.environ, "EQR_CASE": "europris_data", "EQR_MAP": str(cell_map)})
    assert res.returncode == 0, res.stdout + res.stderr
    assert json.loads(cell_map.read_text(encoding="utf8")) == json.loads(MAP.read_text(encoding="utf8"))


def test_committed_workbook_passes_its_checks(wb):
    book, reg = wb
    c = reg["cells"]
    assert str(book["Checks"][c["Checks|master"]].value).startswith(("ALL CHECKS OK", "OK"))
    assert book["DCF"][c["DCF|dcf_ps"]].value == pytest.approx(DCF_PS, abs=0.01)
    assert book["DCF"][c["DCF|tp"]].value == TP
    assert book["DCF"][c["DCF|rating"]].value == "BUY"


def test_2026e_is_nine_months_plus_the_explicit_q4(E, wb):
    """Lesson from the Elkem review: the first forecast year = Q1-Q3 reported + Q4E, the same Q4 in the model and the text."""
    rev, ebit, np_ = row(wb, "is_rev")[0], row(wb, "ebit")[0], row(wb, "np")[0]
    assert rev == pytest.approx(E.G9["rev"] + E.Q4E["rev"], abs=0.5)
    assert ebit == pytest.approx(E.G9["ebit"] + E.Q4E["ebit"], abs=0.5)
    assert np_ == pytest.approx(E.G9["np"] + E.Q4E["np"], abs=1.0)
    assert E.Q4E["ebit"] / (E.G9["ebit"] + E.Q4E["ebit"]) > 0.45          # Q4 is about half of the year's EBIT


def test_segment_build_reproduces_the_workbook_and_the_parts_add_up(E, wb):
    assert row(wb, "fcff", "DCF") == pytest.approx(E._fcff(E._B, E._D), abs=0.5)
    assert row(wb, "is_rev") == pytest.approx(E._B["rev"], abs=0.5)
    s = E.SOTP_ALL["base"]
    assert sum(v for _, v, _ in s["parts"]) / E.MARKET_SHARES == pytest.approx(s["check"], abs=0.01)
    assert s["check"] == pytest.approx(wb[0]["DCF"][wb[1]["cells"]["DCF|dcf_ps"]].value, abs=0.01)
    # the bear case closes ÖoB with exit costs; the bull case reaches 5 % EBIT in 2029
    bear, bull = E._build("bear"), E._build("bull")
    assert bear["s"]["rev"][3] == 0 and max(bear["exit_cost"]) > 1000
    assert bull["s_ebit"][3] / bull["s"]["rev"][3] == pytest.approx(0.05, abs=1e-6)


def test_whatif_file_is_written_for_this_case():
    wi = json.loads((MB / "whatif_runs_europris.json").read_text(encoding="utf8"))
    text = " ".join(wi).lower()
    for word in ("club", "member", "tonne"):
        assert word not in text, word
    for need in ("Norway like-for-like -1pp", "Gross margin -0.5pp", "ÖoB worth nothing", "ÖoB at the target", "NOK 5 % stronger", "SEK 5 % weaker",
                 "Opex +1 %", "WACC +1pp", "WACC -1pp", "Payout 50 %", "Payout 70 %", "Bear story", "Bull story", "Risk-free rate", "Size premium 0.75"):
        assert any(t.startswith(need) for t in wi), need
    # review M4: the like-for-like, gross-margin and opex runs are on the segment build, so they agree with the reverse DCF
    for need in ("Norway like-for-like -1pp", "Gross margin -0.5pp", "Opex +1 %"):
        assert next(t for t in wi if t.startswith(need)).endswith("(segment build)"), need


def test_review_fixes(E, wb):
    """Review 29 Nov 2026: Nordic home-index beta, RONIC 10 %, scenario switch from 2027E equal to the story runs, weighted-average EPS."""
    assert E._wacc()[2] == pytest.approx(0.855, abs=0.002) and E.TERMINAL["ronic"] == 0.10
    assert E.STORY_VALUE["bear"] == pytest.approx(E._wb_value(E._wbkeys(E.BASE), dict(price=E._PX_BEAR, cogs=E._CG_BEAR))[0], abs=1e-6)
    assert row(wb, "is_rev")[0] == pytest.approx(E.G9["rev"] + E.Q4E["rev"], abs=0.5)            # the switch leaves 2026E alone (base)
    assert [round(n / s_, 2) for n, s_ in zip([375.4, 803.6, 1081.8, 1020.0, 908.6, 837.2, 807.1], E.HIST["shares"])] == E.EPS_REPORTED
    assert not any("ÖoB (segment Sweden) EBIT for 2026 below NOK -157m" in t for t in E.KILL_TEXT)


def test_kill_list_is_dated_and_not_breached_at_publication(E):
    assert len(E.KILL_TEXT) >= 5 and all("20" in t for t in E.KILL_TEXT)        # every criterion names when it is measured
    sys.path.insert(0, str(DB / "report"))
    try:
        from rb_data import kill_list_of
    finally:
        sys.path.remove(str(DB / "report"))
    kl = kill_list_of(E, "europris_data", "2026-11-27")
    assert kl["text"] == E.KILL_TEXT and len(kl["model"]) == len(E.KILL)


def test_gate_refuses_the_reviewed_case_and_the_sections_render(tmp_path, E):
    """Reviewed edition (29 Nov 2026): the DCF is +5 % from the price and no driver differs by 1pp from what the price implies, so the case gate
    (ANALYSE.md 1.3, 'no gap, no case') refuses the report – also with --skip-gate. The sections still render with the model's Q4."""
    args = [sys.executable, "build_report.py", "--model", str(XLSX), "--map", str(MAP), "--out-dir", str(tmp_path), "--skip-gate", "--html-only",
            "--date", "2026-11-29", "--no-publish", "--no-store"]
    res = subprocess.run(args, cwd=DB, env={**os.environ, "EQR_CASE": "europris_data", "PYTHONIOENCODING": "utf-8"}, capture_output=True, text=True)
    assert res.returncode == 2 and "Case gate (reverse DCF)" in res.stdout and "no driver differs" in res.stdout
    for p in (str(DB), str(DB / "report")):
        sys.path.insert(0, p)
    import rb_sections as S
    from rb_data import Report
    r = Report(str(XLSX), str(MAP), "europris_data", str(tmp_path))
    html = S.quarter_preview(r) + S.company_overview(r) + S.deep_dives(r) + S.competition(r) + S.valuation(r)
    assert "Q4 2026 preview" in html and "less the reported Q1-Q3 2026" in html
    assert f"group EBIT NOK {E.Q4E['ebit']:,.0f}m".replace(",", " ") in html       # the quarter text's Q4 = the model's 2026E less Q1-Q3 (test above)
    for left_over in ("Members ('000)", "ARPM", "country EBITDA", "Clubs", "tonnes", "(kt)"):
        assert left_over not in html, left_over
