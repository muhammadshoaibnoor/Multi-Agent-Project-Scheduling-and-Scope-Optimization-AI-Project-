# Milestone 2 — Midterm Scheduling Engine & Initial Benchmarks

This folder contains the **earlier core modules** built up to the midterm stage:
- Data model (`models.py`), acyclic generator (`generator.py`), and PSPLIB `.sm` loader (`psplib_loader.py` + `data/sample_j30_1.sm`, `data/psplib_best_known.csv`).
- Shared Serial SGS + validity checker (`scheduler_core.py`), Greedy baseline (`greedy.py`), metrics (`metrics.py`), from-scratch Genetic Algorithm (`genetic.py`), and OR-Tools CP-SAT comparison (`cpsat_solver.py`).
- Initial Experiments 1–3 (`exp_part1.py`, `plots.py`, `results/`) and core unit tests (`tests/test_scheduler.py`).

## How to Run Milestone 2 Modules (PowerShell)

Run from `CCP-Project/` once all Milestone 2 day folders (`day_01`–`day_10`) are present:

```powershell
# Add all M2 daily folders to PYTHONPATH
$m2 = (Get-ChildItem milestone_2\day_* -Directory | ForEach-Object { $_.FullName }) -join ';'
$env:PYTHONPATH = $m2

# Run Milestone 2 unit tests
python -m pytest milestone_2\day_10_2026-12-20\tests\test_scheduler.py -v

# Run Milestone 2 baseline vs GA vs CP-SAT demo (outputs saved to results/)
python -c "from pathlib import Path; from exp_part1 import run_exp1, run_exp2, run_exp3; r=Path('m2_out'); r.mkdir(exist_ok=True); print(run_exp2(r)[['instance','greedy_makespan','ga_makespan','cpsat_makespan']])"
```

## Initial Milestone 2 Results Summary
- **Exp 1 (`exp1_comparison.csv`):** GA cuts makespan and eliminates overtime (`$0` vs `$300–$967` for Greedy on 10–60 tasks) and achieves fewer missed deadlines than both Greedy and CP-SAT across sizes `10–120`.
- **Exp 2 (`exp2_psplib_gap.csv`):** On PSPLIB `j30`, Greedy averages `12.11%` gap above 1-resource CP-SAT while GA averages `0.75%`. On `j60`, GA matches CP-SAT (`0.00%` gap).
- **Exp 3 (`exp3_scalability.csv`):** GA scales smoothly (`0.25s` at 10 tasks to `5.59s` at 120 tasks), while CP-SAT hits its `10s` timeout from 20 tasks onward.
