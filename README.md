# Multi-Agent Project Scheduling and Scope Optimization

**Course:** CSC-360 – Artificial Intelligence (Complex Computing Problem, Semester 5 – Fall 2026)  
**Institution:** Namal University, Mianwali  
**Track:** Track B (Software-based AI System)  
**Supervisor:** Dr. Shafiq Ur Rehman Khan  
**Group Members:** Shuaib (Muhammad Shoaib, `Num-Bscs-2024-57`) & Tayyab (Tayyab Shahzad, `Num-Bscs-2024-77`)

---

## Project Overview

Small software and digital marketing teams work with limited developers, fixed deadlines, and interdependent tasks. When a client requests a mid-project feature change, managers usually guess which tasks slip, what deadline to promise, and how much to charge.

This system combines:
1. **RCPSP Schedulers:** Earliest-deadline-first **Greedy** baseline, a **from-scratch Genetic Algorithm (GA)** with precedence-safe OX1 crossover and Serial Schedule Generation Scheme (SGS), and a **Google OR-Tools CP-SAT** reference solver.
2. **AI Change-Request Agent:** **Gemini LLM** (`google-genai`) with automatic **offline regex/keyword fallback** to extract structured tasks and dependencies from plain-English client requests, followed by human-in-the-loop editing.
3. **Mid-Project Repair & Uncertainty Analysis:** Compares full GA rescheduling (`reschedule_from_scratch`) against minimal-disruption repair (`repair_schedule`), plus 200-run **Monte Carlo** duration-noise robustness testing.
4. **Interactive App & Persistence:** A 5-tab **Streamlit** UI backed by **SQLite** (`projects`, `schedules`, `change_requests`).

---

## Repository Layout

- `milestone_2/` — Midterm modules (`models`, `generator`, `psplib_loader`, `scheduler_core`, `greedy`, `metrics`, `genetic`, `cpsat_solver`, `plots`, initial Experiments 1–3, and scheduler unit tests).
- `milestone_3/` — Complete final software system (adds `change_request`, `uncertainty`, `agent`, `database`, Streamlit 5-tab UI, Experiments 4–7, full test suite, and defense docs).
- `UPLOAD_SCHEDULE.md` — Day-by-day commit and push plan (`2026-12-11` to `2026-12-20`) alternating between Shuaib and Tayyab.

---

## Quick Start (Final System — Milestone 3)

```powershell
# 1. Install pinned dependencies (Python 3.10+)
pip install -r requirements.txt

# 2. Optional: set Gemini API key in PowerShell (falls back to rules if omitted)
$env:GEMINI_API_KEY="your_key_here"

# 3. Combine Milestone 3 daily folders on PYTHONPATH (or see milestone_3/README.md)
$m3 = (Get-ChildItem milestone_3\day_* -Directory | ForEach-Object { $_.FullName }) -join ';'
$env:PYTHONPATH = $m3

# 4. Run tests and experiments
python -m pytest milestone_3\day_10_2026-12-20\tests -v
python milestone_3\day_10_2026-12-20\experiments.py

# 5. Launch the Streamlit web app
python -m streamlit run milestone_3\day_09_2026-12-19\app.py
```

---

## Benchmark Dataset & Credits

- **PSPLIB Benchmark:** Includes offline sample `data/sample_j30_1.sm`, `10` `j30` + `5` `j60` instances from the Project Scheduling Problem Library (Kolisch & Sprecher; optimal makespans by Demeulemeester & Herroelen, mirrored via GitHub `ShimShtern/rcpsp-astar-vs-branch-and-bound` and `LeminEly/RCPSP_algo`).
- **Libraries Credited:**
  - `ortools` (Google OR-Tools CP-SAT solver) — reference constraint programming solver (`cpsat_solver.py`)
  - `google-genai` (Google Gemini SDK) — natural-language request extraction (`agent.py`)
  - `streamlit` — interactive web application (`app.py`, `ui_tabs.py`, `ui_change_tabs.py`)
  - `numpy`, `pandas`, `matplotlib`, `pytest`, and Python standard library `sqlite3`
- **Original From-Scratch Implementation:** `genetic.py`, `scheduler_core.py`, `greedy.py`, `generator.py`, `psplib_loader.py`, `change_request.py`, `uncertainty.py`, `metrics.py`, rule-based NLP fallback in `agent.py`, and `database.py` were written from scratch by the team.
