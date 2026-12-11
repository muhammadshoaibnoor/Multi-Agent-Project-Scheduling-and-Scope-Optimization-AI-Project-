# Daily Upload Schedule (`2026-12-11` to `2026-12-20`)

**Important:** Never backdate commits or push future folders early. Push **only** the folder matching the real calendar date, using the assigned author's `git config`.

> **Note for Tayyab:** Before your first commit on `2026-12-12`, replace `<TAYYAB_EMAIL>` below with your confirmed GitHub/Namal email.

---

## Schedule Overview

| Day | Date | Member | Milestone 2 Folder | Milestone 3 Folder |
|---:|---|---|---|---|
| 01 | 2026-12-11 | **Shuaib** | `day_01_2026-12-11` (`models.py`) | `day_01_2026-12-11` (`models.py`, `generator.py`) |
| 02 | 2026-12-12 | **Tayyab** | `day_02_2026-12-12` (`generator.py`) | `day_02_2026-12-12` (`psplib_loader.py`, `data/`) |
| 03 | 2026-12-13 | **Shuaib** | `day_03_2026-12-13` (`psplib_loader.py`, `data/` sample) | `day_03_2026-12-13` (`scheduler_core.py`, `greedy.py`) |
| 04 | 2026-12-14 | **Tayyab** | `day_04_2026-12-14` (`scheduler_core.py`) | `day_04_2026-12-14` (`metrics.py`, `genetic.py`) |
| 05 | 2026-12-15 | **Shuaib** | `day_05_2026-12-15` (`greedy.py`) | `day_05_2026-12-15` (`cpsat_solver.py`, `plots.py`) |
| 06 | 2026-12-16 | **Tayyab** | `day_06_2026-12-16` (`metrics.py`) | `day_06_2026-12-16` (`change_request.py`, `uncertainty.py`) |
| 07 | 2026-12-17 | **Shuaib** | `day_07_2026-12-17` (`genetic.py`) | `day_07_2026-12-17` (`agent.py`, `tests_requests.json`) |
| 08 | 2026-12-18 | **Tayyab** | `day_08_2026-12-18` (`cpsat_solver.py`, `plots.py`) | `day_08_2026-12-18` (`database.py`, `plots_extra.py`, `exp_part1.py`) |
| 09 | 2026-12-19 | **Shuaib** | `day_09_2026-12-19` (`exp_part1.py`, initial `results/`) | `day_09_2026-12-19` (`ui_tabs.py`, `ui_change_tabs.py`, `app.py`, `.streamlit/`) |
| 10 | 2026-12-20 | **Tayyab** | `day_10_2026-12-20` (`tests/test_scheduler.py`) | `day_10_2026-12-20` (`exp_part2.py`, `experiments.py`, `results/`, `tests/`, `DEFENSE.md`, `PROJECT_EXPLANATION.md`) |

---

## Exact Daily Git Commands (Run Inside `CCP-Project/`)

### Day 01 — 2026-12-11 (Shuaib) — *Pushed on Setup Day*
```powershell
git config user.name "Shuaib"
git config user.email "bscs24f57@namal.edu.pk"
git add README.md requirements.txt .gitignore UPLOAD_SCHEDULE.md milestone_2/README.md milestone_3/README.md milestone_2/day_01_2026-12-11 milestone_3/day_01_2026-12-11
git commit -m "M2+M3 Day 01: initialize repo, data models, and DAG generator (Shuaib)"
git push -u origin main
```

### Day 02 — 2026-12-12 (Tayyab)
```powershell
git config user.name "Tayyab"
git config user.email "<TAYYAB_EMAIL>"
git add milestone_2/day_02_2026-12-12 milestone_3/day_02_2026-12-12
git commit -m "M2+M3 Day 02: add DAG generator and PSPLIB dataset loader (Tayyab)"
git push origin main
```

### Day 03 — 2026-12-13 (Shuaib)
```powershell
git config user.name "Shuaib"
git config user.email "bscs24f57@namal.edu.pk"
git add milestone_2/day_03_2026-12-13 milestone_3/day_03_2026-12-13
git commit -m "M2+M3 Day 03: add PSPLIB loader, SGS core, and greedy baseline (Shuaib)"
git push origin main
```

### Day 04 — 2026-12-14 (Tayyab)
```powershell
git config user.name "Tayyab"
git config user.email "<TAYYAB_EMAIL>"
git add milestone_2/day_04_2026-12-14 milestone_3/day_04_2026-12-14
git commit -m "M2+M3 Day 04: add Serial SGS, metrics, and from-scratch GA (Tayyab)"
git push origin main
```

### Day 05 — 2026-12-15 (Shuaib)
```powershell
git config user.name "Shuaib"
git config user.email "bscs24f57@namal.edu.pk"
git add milestone_2/day_05_2026-12-15 milestone_3/day_05_2026-12-15
git commit -m "M2+M3 Day 05: add greedy baseline, CP-SAT solver, and plots (Shuaib)"
git push origin main
```

### Day 06 — 2026-12-16 (Tayyab)
```powershell
git config user.name "Tayyab"
git config user.email "<TAYYAB_EMAIL>"
git add milestone_2/day_06_2026-12-16 milestone_3/day_06_2026-12-16
git commit -m "M2+M3 Day 06: add metrics, change repair, and Monte Carlo simulation (Tayyab)"
git push origin main
```

### Day 07 — 2026-12-17 (Shuaib)
```powershell
git config user.name "Shuaib"
git config user.email "bscs24f57@namal.edu.pk"
git add milestone_2/day_07_2026-12-17 milestone_3/day_07_2026-12-17
git commit -m "M2+M3 Day 07: add GA solver and Gemini/fallback request agent (Shuaib)"
git push origin main
```

### Day 08 — 2026-12-18 (Tayyab)
```powershell
git config user.name "Tayyab"
git config user.email "<TAYYAB_EMAIL>"
git add milestone_2/day_08_2026-12-18 milestone_3/day_08_2026-12-18
git commit -m "M2+M3 Day 08: add CP-SAT, plots, SQLite DB, and Exp 1-3 runner (Tayyab)"
git push origin main
```

### Day 09 — 2026-12-19 (Shuaib)
```powershell
git config user.name "Shuaib"
git config user.email "bscs24f57@namal.edu.pk"
git add milestone_2/day_09_2026-12-19 milestone_3/day_09_2026-12-19
git commit -m "M2+M3 Day 09: add M2 initial results and M3 Streamlit UI app (Shuaib)"
git push origin main
```

### Day 10 — 2026-12-20 (Tayyab)
```powershell
git config user.name "Tayyab"
git config user.email "<TAYYAB_EMAIL>"
git add milestone_2/day_10_2026-12-20 milestone_3/day_10_2026-12-20
git commit -m "M2+M3 Day 10: add full tests, Exp 4-7 results, and defense docs (Tayyab)"
git push origin main
```
