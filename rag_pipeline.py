from app.retrieval.hybrid_retriever import retrieve
from app.retrieval.rbac_filter import filter_chunks
from app.generation.prompt import build_prompt
from app.generation.generator import generate_answer

def run_rag(query, role):
    results = retrieve(query)
    filtered = filter_chunks(results, role)

    if not filtered:
        return {"answer": "Access denied or no data"}

    context = "\n".join([c["metadata"]["source"] for c in filtered])
    prompt = build_prompt(context, query)
    answer = generate_answer(prompt)

    return {"answer": answer, "sources": filtered}
