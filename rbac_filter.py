def filter_chunks(chunks, role):
    return [c for c in chunks if role in c["metadata"].get("allowed_roles", [])]
