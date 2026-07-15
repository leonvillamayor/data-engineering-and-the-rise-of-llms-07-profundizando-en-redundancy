from datasketch import MinHash

m1 = MinHash(num_perm=128)
for token in par_a["output"].split():
    m1.update(token.encode("utf-8"))

m2 = MinHash(num_perm=128)
for token in par_b["output"].split():
    m2.update(token.encode("utf-8"))

print(m1.jaccard(m2))  # ≈ Jaccard real, pero sin materializar conjuntos