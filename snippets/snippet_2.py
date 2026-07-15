"""
Episodio 7 — Profundizando en Redundancy
========================================
Métrica: Jaccard (similitud entre conjuntos sin vectores).

RECAP (puente desde E6):
  E6 cerró con la regla "dataset pequeño y prístino > grande y ruidoso".
  E7 da una herramienta concreta para 'pristino': detectar pares
  del dataset completo que pasan las tres verjas del bucle de
  producción pero dicen lo mismo con palabras distintas (redundancia).
  Unidad de análisis: el par completo {instruction, input, output}.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable


# ---------------------------------------------------------------------------
# 1) Núcleo: Jaccard puro
# ---------------------------------------------------------------------------
def jaccard_similarity(a: set[str], b: set[str]) -> float:
    """
    |A ∩ B| / |A ∪ B|. Devuelve 0.0 si ambos conjuntos están vacíos.
    """
    if not a and not b:
        return 0.0
    inter = len(a & b)
    union = len(a | b)
    return inter / union


# ---------------------------------------------------------------------------
# 2) Analogía: las dos manos de la baraja (del guion del episodio)
# ---------------------------------------------------------------------------
def manos_baraja() -> tuple[set[str], set[str]]:
    """Devuelve las dos manos de 5 naipes usadas en la explicación."""
    mano_a = {
        "Rey de copas", "Sota de oros", "Caballo de bastos",
        "As de espadas", "Rey de espadas",
    }
    mano_b = {
        "Rey de copas", "As de oros", "Caballo de bastos",
        "Sota de bastos", "Rey de espadas",
    }
    return mano_a, mano_b


# ---------------------------------------------------------------------------
# 3) De par a conjunto: tokenización del OUTPUT del par
# ---------------------------------------------------------------------------
# Contrato del curso (E5): par = {instruction, input, output}.
# Para redundancy entre pares comparamos el campo `output`, que es donde
# "se dicen cosas distintas con las mismas palabras". La instrucción y el
# input son contrato; el output es la respuesta esperada, la zona ruidosa.

@dataclass(frozen=True)
class Pair:
    instruction: str
    input: str
    output: str


_WORD_RE = re.compile(r"\w+", flags=re.UNICODE)


def tokens_of_output(pair: Pair) -> set[str]:
    """
    Normaliza y tokeniza el output de un par.
    - minúsculas
    - solo caracteres alfanuméricos (acentos se mantienen vía \w+ con UNICODE)
    - conjunto, no multiconjunto (Jaccard clásico)
    """
    return {m.group(0).lower() for m in _WORD_RE.finditer(pair.output)}


# ---------------------------------------------------------------------------
# 4) Detección de redundancia en el dataset completo
# ---------------------------------------------------------------------------
def pares_redundantes(
    pairs: Iterable[Pair],
    threshold: float = 0.7,
) -> list[tuple[int, int, float]]:
    """
    Compara cada par con todos los demás sobre el conjunto de tokens
    de su `output`. Devuelve tuplas (i, j, sim) con sim >= threshold.

    Coste: O(N^2) en comparaciones — apropiado para datasets 'prístinos'
    y pequeños típicos del flujo del curso (no para millones de pares;
    ahí entra MinHashLSH en el siguiente bloque del episodio).
    """
    token_sets: list[set[str]] = [tokens_of_output(p) for p in pairs]
    hits: list[tuple[int, int, float]] = []
    for i in range(len(token_sets)):
        for j in range(i + 1, len(token_sets)):
            sim = jaccard_similarity(token_sets[i], token_sets[j])
            if sim >= threshold:
                hits.append((i, j, sim))
    return hits


# ---------------------------------------------------------------------------
# 5) Demo: manos + mini dataset del curso
# ---------------------------------------------------------------------------
def _demo_manos() -> None:
    a, b = manos_baraja()
    sim = jaccard_similarity(a, b)
    print("[Manos de baraja]")
    print(f"  A = {sorted(a)}")
    print(f"  B = {sorted(b)}")
    print(f"  A ∩ B = {sorted(a & b)}  -> {len(a & b)} cartas")
    print(f"  A ∪ B = {sorted(a | b)}  -> {len(a | b)} cartas")
    print(f"  Jaccard(A, B) = {sim:.4f}\n")


def _demo_curso() -> None:
    # Dos pares que pasan las tres verjas (formato, juez, esquema) pero
    # dicen prácticamente lo mismo con palabras distintas -> redundancy.
    pares: list[Pair] = [
        Pair(
            instruction="Resume el chunk en una frase.",
            input="<chunk sobre fotosíntesis>",
            output="La fotosíntesis convierte luz solar en energía química "
                   "mediante cloroplastos en las hojas.",
        ),
        Pair(
            instruction="Resume el chunk en una frase.",
            input="<chunk sobre fotosíntesis>",
            output="En las hojas, los cloroplastos realizan la fotosíntesis, "
                   "proceso que transforma la luz del sol en energía química.",
        ),
        Pair(
            instruction="Lista los personajes del chunk.",
            input="<chunk sobre Don Quijote>",
            output="Don Quijote y Sancho Panza cabalgan por La Mancha.",
        ),
    ]

    print("[Dataset del curso — 3 pares]")
    hits = pares_redundantes(pares, threshold=0.5)
    for i, j, sim in hits:
        print(f"  par[{i}] ~ par[{j}]  -> Jaccard = {sim:.4f}  (REDUNDANTE)")
    print(f"  total pares redundantes: {len(hits)}\n")


def main() -> None:
    _demo_manos()
    _demo_curso()
    print("[Puente a E8]")
    print("  Jaccard ve palabras; antes de escalar a MinHashLSH conviene")
    print("  preguntarse cómo *codificamos* los tokens del output → E8:")


if __name__ == "__main__":
    main()