from jinja2 import Environment, FileSystemLoader
import pathlib, datetime

def render_report(study_card: dict, results: dict, balance: dict, out_path: str="data/runs/report.md"):
    env = Environment(loader=FileSystemLoader("src/agent_ehr/templates/reports"))
    tmpl = env.get_template("default_report.md.j2")
    md = tmpl.render(study=study_card, results=results, balance=balance, ts=datetime.datetime.utcnow().isoformat())
    path = pathlib.Path(out_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(md)
    return str(path)
