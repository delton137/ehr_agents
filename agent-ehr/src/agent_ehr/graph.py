from langgraph.graph import StateGraph, END
from google.cloud import bigquery
from .agents.planner import plan_study
from .agents.mapper import map_concepts
from .agents.builder import build_analysis_matrix
from .agents.analyst import analyze_and_report

def build_graph(project: str, dataset: str):
    client = bigquery.Client()

    def node_plan(state):
        card = plan_study(state["spec"])
        return {"study_card": card}

    def node_map(state):
        refs = map_concepts(state["study_card"], client, project, dataset)
        return {"concept_refs": refs}

    def node_build(state):
        table_id = build_analysis_matrix(client, state["study_card"], state["concept_refs"], project, dataset)
        return {"matrix_table": table_id}

    def node_analyze(state):
        out = analyze_and_report(client, state["matrix_table"], state["study_card"])
        return out

    g = StateGraph(dict)
    g.add_node("plan", node_plan)
    g.add_node("map", node_map)
    g.add_node("build", node_build)
    g.add_node("analyze", node_analyze)
    g.add_edge("plan","map"); g.add_edge("map","build"); g.add_edge("build","analyze"); g.add_edge("analyze", END)
    g.set_entry_point("plan")
    return g.compile()
