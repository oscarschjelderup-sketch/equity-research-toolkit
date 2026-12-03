"""Run an Excel automation script again when Excel rejects a call while busy (RPC_E_CALL_REJECTED; DISP_E_MEMBERNOTFOUND while opening).

A hidden Excel instance that is still busy (opening, recalculating, an add-in loading) answers COM calls with 0x80010001. pywin32 has
no message filter to wait for it, so the scripts that drive Excel (excel_finalize, stress_test, whatif_runs, sotp_runs) call
`rerun_on_busy(__file__)` first: the script then runs as a child process, and a run that fails with exactly that error is started
again (at most three attempts, ten seconds apart) after the Excel processes the failed attempt left behind are closed – only those that
did not exist before the attempt. Any other failure is passed through unchanged, so a real error still stops the build."""
import os
import subprocess
import sys
import time

BUSY = ("-2147418111", "-2147352573")   # RPC_E_CALL_REJECTED, and DISP_E_MEMBERNOTFOUND which a hidden Excel that is still opening the
                                        # workbook returns for Range on a sheet it has not finished loading (seen on the same lines that pass on a rerun)
ATTEMPTS = 3


def _excel_pids() -> set:
    try:
        out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq EXCEL.EXE", "/FO", "CSV", "/NH"], capture_output=True, text=True).stdout
    except OSError:
        return set()
    return {line.split('","')[1] for line in out.splitlines() if line.startswith('"EXCEL.EXE"')}


def rerun_on_busy(script: str) -> None:
    """Call at the top of an Excel script. Returns at once inside the child run (or off Windows); otherwise never returns."""
    if os.name != "nt" or os.environ.get("EQR_XL_ATTEMPT"):
        return
    for attempt in range(1, ATTEMPTS + 1):
        before = _excel_pids()
        res = subprocess.run([sys.executable, script, *sys.argv[1:]], env={**os.environ, "EQR_XL_ATTEMPT": str(attempt)},
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        busy = res.returncode != 0 and any(code in (res.stdout + res.stderr) for code in BUSY)
        if not busy or attempt == ATTEMPTS:
            sys.stdout.write(res.stdout)
            sys.stderr.write(res.stderr)
            if attempt > 1:
                print(f"(xl_retry: Excel was busy – succeeded on attempt {attempt})" if res.returncode == 0 else
                      f"(xl_retry: attempt {attempt} failed{' – Excel still busy' if busy else ' with another error'})")
            sys.exit(res.returncode)
        for pid in _excel_pids() - before:      # the failed attempt's own hidden Excel, if Quit was rejected too
            subprocess.run(["taskkill", "/PID", pid, "/F"], capture_output=True)
        time.sleep(10)
