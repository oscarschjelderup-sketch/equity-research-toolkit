"""The template changes and process checks added after the review of the first Elkem edition (DECISIONS.md 2026-11-27):
first-forecast-year inputs (zero by default), the cost-per-unit COGS basis, scenario paths, the kill-criterion override, the audit's
process checks C1/C2/C4 and the report gate's what-if check C3. Runs without Excel."""
import json
import os
import subprocess
import sys
import types
from pathlib import Path

import openpyxl
import pytest

ROOT = Path(__file__).resolve().parents[1]
MB, DB = ROOT / "model_builder", ROOT / "deck_builder"
EXAMPLE_XLSX = ROOT / "Equity_Research_DCF_Toolkit.xlsx"
SATS_XLSX = ROOT / "examples" / "SATS" / "SATS_ASA_DCF_Model.xlsx"
ELKEM_XLSX = ROOT / "examples" / "ELKEM" / "Elkem_ASA_DCF_Model.xlsx"
NEW_INPUTS = ("netfin_fc1", "special_fc1", "eq_other_fc1", "other_cf_fc1", "ncl_chg_fc1")


def _import(name, where):
    sys.path.insert(0, str(where))
    try:
        if name in sys.modules:
            del sys.modules[name]
        return __import__(name)
    finally:
        sys.path.remove(str(where))


def _cell(xlsx, cmap, key):
    cells = json.loads((MB / cmap).read_text(encoding="utf8"))["cells"]
    return openpyxl.load_workbook(xlsx, data_only=True)[key.split("|")[0]][cells[key]].value


@pytest.mark.parametrize("xlsx, cmap", [(EXAMPLE_XLSX, "model_map.json")])
def test_new_inputs_default_to_the_old_behaviour(xlsx, cmap):
    """Older cases: every first-year item is zero, COGS stays a share of revenue and there are no scenario-path rows."""
    for k in NEW_INPUTS:
        assert _cell(xlsx, cmap, f"Inputs|{k}") == 0, k
    assert _cell(xlsx, cmap, "Inputs|cogs_mode") == 1
    rows = json.loads((MB / cmap).read_text(encoding="utf8"))["rows"]
    assert not any(k.startswith("Drivers|sp_") for k in rows)


def test_sats_third_edition_rolls_2026e_from_the_reported_balance_sheet():
    """SATS (3 Dec 2026): 2026E = 9M reported + Q4E, the first-year items and distributions come from the data module, and the
    workbook's 2026E equity and net debt equal 30 Sep 2026 plus the Q4E items (DECISIONS.md 2026-12-03)."""
    sats = _import("sats_data", MB)
    for k in NEW_INPUTS + ("div_fc1", "bb_fc1", "bb_fc1_after", "other_adj"):
        assert _cell(SATS_XLSX, "model_map_sats.json", f"Inputs|{k}") == pytest.approx(sats.MARKET.get(k, 0.0)), k
    rows = json.loads((MB / "model_map_sats.json").read_text(encoding="utf8"))["rows"]
    model = openpyxl.load_workbook(SATS_XLSX, data_only=True)["Model"]
    v = lambda key: model[f"L{rows['Model|' + key]}"].value   # noqa: E731
    assert v("is_rev") == pytest.approx(sats.YTD["rev"] + sats.Q4E["rev"], abs=0.01)
    assert v("ebitda") == pytest.approx(sats.YTD["ebitda"] + sats.Q4E["ebitda"], abs=0.01)
    assert v("np_sh") == pytest.approx(sats.YTD["np_sh"] + sats.Q4E["np"], abs=0.05)
    assert v("nibd") == pytest.approx(sats.NIBD26_TARGET, abs=0.05)
    assert v("equity") == pytest.approx(sats.MARKET["equity_q"] + sats.Q4E["np"] - sats.BB_OCT_NOV - sats.BB_DEC, abs=0.1)


def test_elkem_uses_paths_unit_costs_and_first_year_items(tmp_path):
    out, cmap = tmp_path / "elkem.xlsx", tmp_path / "map.json"
    res = subprocess.run([sys.executable, "build_model.py", str(out)], cwd=MB, capture_output=True, text=True,
                         env={**os.environ, "EQR_CASE": "elkem_data", "EQR_MAP": str(cmap)})
    assert res.returncode == 0, res.stdout + res.stderr
    reg = json.loads(cmap.read_text(encoding="utf8"))
    wb = openpyxl.load_workbook(out)
    live = wb["Drivers"][f"M{reg['rows']['Drivers|px_a']}"].value
    assert "CHOOSE(" in live and f"M{reg['rows']['Drivers|sp_px_a_bear']}" in live
    fix = wb["Drivers"][f"M{reg['rows']['Drivers|fix_real']}"].value
    assert f"M{reg['rows']['Drivers|sp_fix_real_bear']}" in fix                  # the path also reaches the fix_real branch
    cogs = wb["Model"][f"M{reg['rows']['Model|cogs']}"].value
    assert "ucost_a" not in cogs and f"M{reg['rows']['Model|ucost_a']}" in cogs and f"M{reg['rows']['Model|grant']}" in cogs
    first = wb["Model"][f"L{reg['rows']['Model|equity']}"].value
    assert reg["cells"]["Inputs|eq_other_fc1"].replace("$", "") in first.replace("$", "")
    th = reg["cells"]["Thesis|kc1_latest"]
    assert isinstance(wb["Thesis"][th].value, float)                         # kill criterion 1 carries the LTM observation


def _elkem_case():
    audit = _import("audit", MB)
    return audit, audit.Case(ELKEM_XLSX, MB / "model_map_elkem.json", "elkem_data")


def test_process_checks_pass_on_the_second_edition():
    audit, case = _elkem_case()
    res = {r.id: r for r in audit.process_checks(case)}
    assert res["C1"].status == audit.PASS, res["C1"].detail
    assert res["C2"].status == audit.PASS, res["C2"].detail
    assert res["C4"].status == audit.PASS, res["C4"].detail


def test_process_checks_catch_the_three_first_edition_errors():
    """A forecast year below the year to date (F1), a forecast equity far from the reported one (F2) and a kill criterion
    already breached (M7) each raise a FLAG."""
    audit, case = _elkem_case()
    real = case.data
    case.data = types.SimpleNamespace(
        YTD=dict(real.YTD, np=5000.0, np_sh=4500.0),                       # far more profit "already booked" than the model's year
        MARKET=dict(real.MARKET, equity_q=25000.0),                         # reported equity twice the model's
        KILL=real.KILL,
        KILL_OBS=[dict(label="Silicon EBITDA margin", obs=[("Q1", 0.01), ("Q2", 0.02)], op="below", threshold=0.05, n=2)])
    case.reasons = {}
    res = {r.id: r for r in audit.process_checks(case)}
    assert res["C1"].status == audit.FLAG and "below what is already reported" in res["C1"].detail
    assert res["C2"].status == audit.FLAG
    assert res["C4"].status == audit.FLAG and "already breach" in res["C4"].detail


class _Rep:
    def __init__(self, case, wi, cited=None):
        self.case, self._wi, self.rep = case, wi, {"whatif_cited": cited or []}

    def whatif(self):
        return self._wi, "whatif_runs_test.json"


def test_whatif_gate_refuses_a_file_from_another_case():
    rb_gate = _import("rb_gate", DB / "report")
    base = dict(dcf=10.0, tp=11, m30=0.1, m33=0.1, rev33=100.0)
    other = {"Base case": base, "No new clubs": dict(base), "_meta": dict(case="sats_data")}
    assert rb_gate.whatif_item(_Rep("elkem_data", other))["ok"] is False
    mine = {"Base case": base, "Silicon price -10 %": dict(base, dcf=5.0), "_meta": dict(case="elkem_data")}
    assert rb_gate.whatif_item(_Rep("elkem_data", mine))["ok"] is True
    assert rb_gate.whatif_item(_Rep("elkem_data", mine, cited=["CO2 compensation 0 %"]))["ok"] is False
    old = {"Base case": base, "No new clubs": dict(base)}                   # untagged, and a run that changes nothing: a flag only
    it = rb_gate.whatif_item(_Rep("elkem_data", old))
    assert it["ok"] is True and it["flag"] is True


def test_committed_whatif_files_are_tagged_or_flagged():
    rb_gate = _import("rb_gate", DB / "report")
    wi = json.loads((MB / "whatif_runs_elkem.json").read_text(encoding="utf8"))
    assert wi["_meta"]["case"] == "elkem_data"
    deck = _import("elkem_deck", DB)
    it = rb_gate.whatif_item(_Rep("elkem_data", wi, deck.CT["report"]["whatif_cited"]))
    assert it["ok"] is True, it["detail"]
