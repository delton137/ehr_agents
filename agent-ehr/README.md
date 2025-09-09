# Agent‑EHR Starter

Lean **4‑agent** system to automate observational cohort studies on **OMOP/BigQuery** (e.g., **All of Us**).  
Designed for **reproducibility**: agents plan → map concepts → build cohorts → analyze & report.

> Generated 2025-09-09T23:30:02.441121Z

## Stack
- Python 3.10+
- LangGraph (orchestration), Pydantic (schemas), Jinja2 (SQL templates)
- BigQuery (google-cloud-bigquery, pandas-gbq)
- Stats: scikit‑learn (propensity/logistic), lifelines (Cox), matplotlib
- Reports: Markdown/Quarto (Markdown template included)

## Repo layout
```
agent-ehr/
  pyproject.toml
  README.md
  src/agent_ehr/
    schemas/         # Pydantic contracts
    tools/           # BigQuery, OMOP, stats, reporting, privacy
    templates/       # SQL + report Jinja templates
    agents/          # 4 agents
    graph.py         # LangGraph wiring
    cli.py           # CLI entrypoint
  data/study_cards/  # example study cards
  tests/             # minimal tests
```

## Quickstart (All of Us / BigQuery)
1. Install deps (inside your environment/Workbench):
   ```bash
   pip install -e .
   ```

2. Create/update a **study card** JSON (example provided: `data/study_cards/hs_pcos_v1.json`).

3. Run the pipeline (replace with your **project** and **dataset**):
   ```bash
   python -m agent_ehr.cli data/study_cards/hs_pcos_v1.json      --project YOUR_GCP_PROJECT      --dataset YOUR_CDR_DATASET
   ```

4. Output:
   - Materialized analysis matrix in `YOUR_CDR_DATASET_scratch.hs_pcos_v1_matrix`
   - Markdown report at `data/runs/report.md`

### Notes
- The starter ships a **case‑control** SQL template. Add/extend templates for **new‑user active comparator** and **measurement** designs.
- **Privacy**: small-cell checks are included; keep all row‑level data inside your secure VM. Do not connect web search inside restricted environments.
- Concept mapping is **deterministic** with OMOP `concept` + `concept_ancestor`. Replace with curated sets for production.

## Tests
```
pytest -q
```

## License
MIT (or update to your preference).
