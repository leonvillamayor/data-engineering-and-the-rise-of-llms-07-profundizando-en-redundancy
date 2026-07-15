def shingles_caracter(texto: str, k: int = 5):
    t = texto.replace(" ", "_")  # colapsa espacios en el shingle
    return {t[i:i+k] for i in range(len(t) - k + 1)}