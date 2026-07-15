from datasketch import MinHash, MinHashLSH

def par_a_minhash(texto: str, num_perm: int = 128) -> MinHash:
    m = MinHash(num_perm=num_perm)
    for shingle in texto.split():
        m.update(shingle.encode("utf-8"))
    return m

lsh = MinHashLSH(threshold=0.8, num_perm=128)
pares = []  # [(id_par, texto_completo), ...]

for pid, texto in pares:
    mh = par_a_minhash(texto)
    lsh.insert(str(pid), mh)

# Consulta: "¿este par nuevo tiene gemelos en el dataset?"
candidatos = lsh.query(par_a_minhash("¿qué es OLAP?"))