# Milestone 3 — Complete Multi-Agent Scheduling & Scope Optimization System

This folder holds the **final complete Track B software system** across `day_01_2026-12-11` through `day_10_2026-12-20`:
- All scheduling algorithms (`greedy`, from-scratch `genetic`, `cpsat_solver`, shared `serial_sgs`) + PSPLIB `j30`/`j60` loader.
- Mid-project change request comparison (`change_request.py`: `reschedule_from_scratch` vs `repair_schedule`).
- Monte Carlo ±30% duration uncertainty simulator (`uncertainty.py`).
- Gemini LLM + offline rule-based request extraction (`agent.py`, `tests_requests.json`) and priced change-order recommender.
- SQLite 3-table persistence (`database.py`) and 5-tab Streamlit web application (`app.py`, `ui_tabs.py`, `ui_change_tabs.py`).
- All 7 experiments, CSVs, PNG charts, error analysis (`results/summary.md`), 10 automated tests (`tests/`), and defense/user guides (`DEFENSE.md`, `PROJECT_EXPLANATION.md`).

## Full Run Instructions & Reproducibility (PowerShell)

Run from `CCP-Project/`:

```powershell
# 1. Install pinned packages
pip install -r requirements.txt

# 2. Optional: enable Gemini LLM parsing (offline rule fallback activates automatically if unset)
$env:GEMINI_API_KEY="your_key_here"

# 3. Add all Milestone 3 daily folders to PYTHONPATH
$m3 = (Get-ChildItem milestone_3\day_* -Directory | ForEach-Object { $_.FullName }) -join ';'
$env:PYTHONPATH = $m3

# 4. Run all 10 unit, integration, and Streamlit UI tests
python -m pytest milestone_3\day_10_2026-12-20\tests -v

# 5. Re-run all 7 reproducible experiments (writes CSV/PNGs to results/)
python milestone_3\day_10_2026-12-20\experiments.py

# 6. Launch the Streamlit web app
python -m streamlit run milestone_3\day_09_2026-12-19\app.py
```

## Evaluation Metrics Beyond Accuracy & Error Analysis
- **Scheduling Quality & Cost:** `makespan`, `missed_deadlines`, `overtime_cost`, `utilization_pct`, `psplib_gap_pct`, `runtime_sec`.
- **Change Stability:** `tasks_moved` (`0.0` for `repair_schedule` vs `7.5–58.0` for full GA rescheduling).
- **Uncertainty Robustness (200 Monte Carlo runs):** `on_time_prob_pct` (`100.00%` CP-SAT, `99.33%` GA, `76.50%` Greedy) and `p90_makespan`.
- **NLP Error Analysis (Exp 7, `18` requests):** Offline rule fallback scored `0` wrong task counts, `0` wrong durations, and `1` missing chained dependency; live Gemini scored `0` wrong task counts, `2` week-to-day duration errors (`1 week` -> `7` vs `5` working days), and `0` missing dependencies.

See `day_10_2026-12-20/results/summary.md`, `day_10_2026-12-20/DEFENSE.md`, and `day_10_2026-12-20/PROJECT_EXPLANATION.md` for full tables, charts, and user guide.
