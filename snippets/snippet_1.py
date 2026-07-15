def jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    return len(a & b) / len(a | b)

tokens_a = {"jaccard", "mide", "interseccion", "sobre", "union"}
tokens_b = {"jaccard", "calcula", "interseccion", "frente", "union"}
print(f"{jaccard(tokens_a, tokens_b):.2f}")  # 0.43