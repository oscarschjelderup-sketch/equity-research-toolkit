"""Template additions for a first forecast year that is mostly reported (DECISIONS.md 2026-12-03), tested on the fictional Example
Company and the committed Elkem workbook only: rent for the first forecast year from Inputs 7 (MARKET['lease_fc1']), the C1 check
against last year's seasonality (YTD['prior']), the quarter preview from the YTD totals when the earlier quarters of the year are not
in QUARTERS, and the disclosures table that wraps. Runs without Excel."""
import json
import os
import re
import subprocess
import sys
import types
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
MB, DB = ROOT / "model_builder", ROOT / "deck_builder"
EXAMPLE_XLSX = ROOT / "Equity_Research_DCF_Toolkit.xlsx"
ELKEM_XLSX = ROOT / "examples" / "ELKEM" / "Elkem_ASA_DCF_Model.xlsx"


def _import(name, where):
    sys.path.insert(0, str(where))
    try:
        if name in sys.modules:
            del sys.modules[name]
        return __import__(name)
    finally:
        sys.path.remove(str(where))


def _case_module(tmp_path, name, body):
    (tmp_path / f"{name}.py").write_text("from example_data import *  # noqa: F401,F403\nimport example_data as _e\n" + body, encoding="utf8")
    return {**os.environ, "EQR_CASE": name, "PYTHONPATH": os.pathsep.join([str(tmp_path), str(MB)]), "PYTHONIOENCODING": "utf-8"}


def test_lease_fc1_is_opt_in_and_sets_the_first_year_rent(tmp_path):
    default = json.loads((MB / "model_map.json").read_text(encoding="utf8"))
    assert "Inputs|lease_fc1" not in default["cells"]                         # older cases keep their layout
    env = _case_module(tmp_path, "example_rent_data", "MARKET = dict(_e.MARKET, lease_fc1=123.4)\n")
    out, cmap = tmp_path / "rent.xlsx", tmp_path / "map.json"
    res = subprocess.run([sys.executable, "build_model.py", str(out)], cwd=MB, capture_output=True, text=True, env={**env, "EQR_MAP": str(cmap)})
    assert res.returncode == 0, res.stdout + res.stderr
    reg = json.loads(cmap.read_text(encoding="utf8"))
    wb = openpyxl.load_workbook(out)
    cell = reg["cells"]["Inputs|lease_fc1"]
    assert wb["Inputs"][cell].value == 123.4
    r = reg["rows"]["Model|lease"]
    first, second = wb["Model"][f"L{r}"].value, wb["Model"][f"M{r}"].value
    assert cell.replace("$", "") in first.replace("$", "") and first.startswith("=-")     # the first forecast year reads Inputs 7
    assert f"L{r}" in second                                                                # later years grow from it


def test_c1_uses_last_years_seasonality_when_given():
    audit = _import("audit", MB)
    case = audit.Case(ELKEM_XLSX, MB / "model_map_elkem.json", "elkem_data")
    real = case.data
    res = {x.id: x for x in audit.process_checks(case)}
    assert "run-rate" in res["C1"].detail
    last = {k: case.hist(row)[-1] for k, row in (("rev", "Model|is_rev"), ("ebitda", "Model|ebitda"), ("np", "Model|np"))}
    case.data = types.SimpleNamespace(YTD=dict(real.YTD, prior={k: v * 0.75 for k, v in last.items()}), MARKET=real.MARKET, KILL=real.KILL,
                                      KILL_OBS=getattr(real, "KILL_OBS", []))
    res = {x.id: x for x in audit.process_checks(case)}
    assert "last year's seasonality" in res["C1"].detail
    # the expected rest of the year is now the year to date x (last full year / same period last year - 1) = a third of it
    m = re.search(r"rev [\d,]+ = 9M 2026 ([\d,]+) \+ rest of year [-\d,]+ \(last year's seasonality ([\d,]+)\)", res["C1"].detail)
    ytd, exp_ = (float(x.replace(",", "")) for x in m.groups())
    assert abs(exp_ - ytd / 3) <= 1


def test_quarter_preview_from_ytd_totals_and_wrapping_disclosures(tmp_path):
    body = ("QUARTERS = dict(_e.QUARTERS, rows={k: v for k, v in _e.QUARTERS['rows'].items() if k != 'Q1 2026'})\n"
            "_h1 = [_e.QUARTERS['rows'][q] for q in ('Q1 2026', 'Q2 2026')]\n"
            "YTD = dict(period='H1 2026', months=6, **{k: sum(q[k] for q in _h1) for k in ('rev', 'ebitda', 'ebitdaal', 'ebit_adj', 'np')})\n")
    env = _case_module(tmp_path, "example_ytd_data", body)
    out = tmp_path / "rep"
    res = subprocess.run([sys.executable, "build_report.py", "--model", str(EXAMPLE_XLSX), "--map", str(MB / "model_map.json"), "--out-dir", str(out),
                          "--skip-gate", "--html-only", "--no-publish", "--date", "2026-11-02"], cwd=DB, env=env, capture_output=True, text=True)
    assert res.returncode == 0, res.stdout + res.stderr
    html = next(out.glob("*_2026-11-02.html")).read_text(encoding="utf-8")
    assert "Q3 2026 preview" in html and "less the reported Q1–Q2 2026 (H1 2026)" in html
    assert "class='kv wrap'" in html                                              # the disclosures box wraps long texts


def test_seasonal_debt_is_opt_in_and_charged_from_the_second_year(tmp_path):
    default = json.loads((MB / "model_map.json").read_text(encoding="utf8"))
    assert "Inputs|seasonal_debt" not in default["cells"]
    env = _case_module(tmp_path, "example_seasonal_data", "MARKET = dict(_e.MARKET, seasonal_debt=0.05)\n")
    out, cmap = tmp_path / "seas.xlsx", tmp_path / "map.json"
    res = subprocess.run([sys.executable, "build_model.py", str(out)], cwd=MB, capture_output=True, text=True, env={**env, "EQR_MAP": str(cmap)})
    assert res.returncode == 0, res.stdout + res.stderr
    reg = json.loads(cmap.read_text(encoding="utf8"))
    wb = openpyxl.load_workbook(out)
    cell = reg["cells"]["Inputs|seasonal_debt"].replace("$", "")
    r = reg["rows"]["Model|netfin"]
    assert cell not in wb["Model"][f"L{r}"].value.replace("$", "")                   # the first forecast year has netfin_fc1 instead
    assert cell in wb["Model"][f"M{r}"].value.replace("$", "")


def test_c5_tests_every_forecast_year():
    audit = _import("audit", MB)
    case = audit.Case(ELKEM_XLSX, MB / "model_map_elkem.json", "elkem_data")
    real = case.data
    res = {x.id: x for x in audit.process_checks(case)}
    assert res["C5"].status == audit.PASS
    # a threshold the base case crosses in a later year (but not the first) is caught; dating it after that year clears it
    margins = case.row("Model|ebit_adj_m")
    th = max(margins[1:]) - 1e-6
    kill = [("EBIT adj. margin", "ebit_adj_m", "above", th, 0.01, "pct")]
    case.data = types.SimpleNamespace(YTD=real.YTD, MARKET=real.MARKET, KILL=kill, KILL_OBS=[])
    case.reasons = {}
    res = {x.id: x for x in audit.process_checks(case)}
    assert res["C5"].status == audit.FLAG
    case.data.KILL = [kill[0] + (dict(from_year=2040),)]
    res = {x.id: x for x in audit.process_checks(case)}
    assert res["C5"].status == audit.PASS
