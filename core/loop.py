from agents.hypothesis import generate_hypotheses
from agents.reasoner import reason
from agents.critic import critique
from agents.improver import improve
from agents.evaluator import evaluate
from tools.web_Search import search_web
from tools.scraper import extract_text

def run_pipeline(query):
    log = []

    hyp = generate_hypotheses(query)
    log.append(("Hypothesis", hyp["text"], hyp["latency"]))

    sources = search_web(query)

    content = ""
    for s in sources:
        content += extract_text(s["url"])

    ans = reason(query, hyp["text"], content)
    log.append(("Answer V1", ans["text"], ans["latency"]))

    scores = []

    for i in range(2):
        crit = critique(ans["text"])
        improved = improve(ans["text"], crit["text"])

        ans = improved
        score = evaluate(ans)
        scores.append(score)

        log.append((f"Iteration {i+1}", ans["text"], ans["latency"]))

    return {
        "log": log,

        "sources": sources,
        "scores": scores
    }




    
