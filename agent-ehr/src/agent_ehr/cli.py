import json, argparse
from .graph import build_graph
from .agents.planner import parse_study_from_pdf

def main():
    ap = argparse.ArgumentParser(description="Run Agent‑EHR pipeline")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("study_card_json", nargs="?")
    group.add_argument("--pdf", help="Path to a study PDF to parse into a StudyCard")
    ap.add_argument("--override", action="append", default=[], help="Override as key=value (dot paths allowed), e.g., exposure.type=drug")
    ap.add_argument("--project", required=True, help="GCP project id")
    ap.add_argument("--dataset", required=True, help="OMOP dataset id (e.g., fc-aou-cdr-prod-ct.C2022Q4R13)")
    args = ap.parse_args()

    if args.pdf:
        # build overrides dict from key=value pairs
        overrides = {}
        for kv in args.override:
            if "=" not in kv:
                continue
            k, v = kv.split("=", 1)
            # naive typing
            if v.isdigit():
                v_cast = int(v)
            elif v.lower() in ("true","false"):
                v_cast = v.lower() == "true"
            else:
                v_cast = v
            # support one-level dot path: a.b=c
            if "." in k:
                a, b = k.split(".", 1)
                overrides.setdefault(a, {})[b] = v_cast
            else:
                overrides[k] = v_cast
        spec = parse_study_from_pdf(args.pdf, overrides=overrides)
    else:
        spec = json.load(open(args.study_card_json))
    app = build_graph(args.project, args.dataset)
    final = app.invoke({"spec": spec})
    print("Report:", final.get("report_path"))
    print("Results:", final.get("results"))

if __name__ == "__main__":
    main()
