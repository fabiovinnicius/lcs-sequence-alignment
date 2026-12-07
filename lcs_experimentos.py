#!/usr/bin/env python3
"""Experimentos do seminário de LCS (Tema 04).

Uso:  python lcs_experimentos.py
Saída: tabelas no terminal + resultados.json (semente fixa = 42).
Os tempos mudam de máquina para máquina; o número de chamadas e o tamanho
da LCS são determinísticos.
"""
import json
import random
import time
import tracemalloc

DNA = "ACGT"
LETRAS = "abcdefghijklmnopqrstuvwxyz"


def lcs(a, b):
    """LCS por programação dinâmica: tabela + reconstrução."""
    m, n = len(a), len(b)
    L = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])
    i, j, out = m, n, []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i -= 1
            j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(out))


def lcs_ingenuo(a, b):
    """Recursão direta da recorrência (sem memoização). Devolve (tamanho, chamadas)."""
    chamadas = 0

    def f(i, j):
        nonlocal chamadas
        chamadas += 1
        if i == 0 or j == 0:
            return 0
        if a[i - 1] == b[j - 1]:
            return f(i - 1, j - 1) + 1
        return max(f(i - 1, j), f(i, j - 1))

    return f(len(a), len(b)), chamadas


def eh_subsequencia(s, t):
    it = iter(t)
    return all(c in it for c in s)


def aleatoria(n, alfabeto, rng):
    return "".join(rng.choice(alfabeto) for _ in range(n))


def mutar(s, p, alfabeto, rng):
    return "".join(
        rng.choice([c for c in alfabeto if c != ch]) if rng.random() < p else ch
        for ch in s
    )


def tempo(f, repeticoes):
    melhor = float("inf")
    for _ in range(repeticoes):
        t0 = time.perf_counter()
        f()
        melhor = min(melhor, time.perf_counter() - t0)
    return melhor


def main():
    res = {}

    # 0) Verificação de corretude contra a recursão direta
    rng = random.Random(42)
    ok = 0
    for _ in range(200):
        a = aleatoria(rng.randint(0, 10), "ABC", rng)
        b = aleatoria(rng.randint(0, 10), "ABC", rng)
        s = lcs(a, b)
        ok += (len(s) == lcs_ingenuo(a, b)[0]
               and eh_subsequencia(s, a) and eh_subsequencia(s, b))
    res["verificacao"] = f"{ok}/200"
    print(f"Verificação (PD x recursão, subsequência de ambas): {ok}/200 OK\n")

    # 1) Tempo x tamanho (DNA, strings independentes)
    rng = random.Random(42)
    res["tamanho"] = []
    print("n      tempo (s)   tempo/(n*n) (µs)   |LCS|")
    for n in (250, 500, 1000, 2000, 4000):
        a, b = aleatoria(n, DNA, rng), aleatoria(n, DNA, rng)
        t = tempo(lambda: lcs(a, b), 3 if n <= 1000 else 1)
        k = len(lcs(a, b)) if n <= 1000 else None
        res["tamanho"].append({"n": n, "tempo": t, "lcs": k})
        print(f"{n:<6} {t:<11.3f} {t / (n * n) * 1e6:<18.3f} {k if k is not None else '-'}")

    # 2) Similaridade (n = 1000, DNA)
    rng = random.Random(42)
    n = 1000
    base = aleatoria(n, DNA, rng)
    casos = [("idênticas (100%)", base),
             ("~90% parecidas", mutar(base, 0.10, DNA, rng)),
             ("~50% parecidas", mutar(base, 0.50, DNA, rng)),
             ("independentes", aleatoria(n, DNA, rng))]
    res["similaridade"] = []
    print("\nSimilaridade (n=1000)   tempo (s)   |LCS|")
    for nome, outra in casos:
        t = tempo(lambda: lcs(base, outra), 3)
        k = len(lcs(base, outra))
        res["similaridade"].append({"caso": nome, "tempo": t, "lcs": k})
        print(f"{nome:<22} {t:<11.3f} {k}")

    # 3) Alfabeto (n = 1000, strings independentes)
    rng = random.Random(42)
    res["alfabeto"] = []
    print("\nAlfabeto (n=1000)   |LCS|   fração")
    for nome, alf in (("DNA (4 símbolos)", DNA), ("letras (26 símbolos)", LETRAS)):
        a, b = aleatoria(n, alf, rng), aleatoria(n, alf, rng)
        k = len(lcs(a, b))
        res["alfabeto"].append({"alfabeto": nome, "lcs": k})
        print(f"{nome:<20} {k:<7} {k / n:.2f}")

    # 4) Recursão ingênua x tabela (pior caso: nenhum símbolo em comum)
    res["ingenuo"] = []
    print("\nPior caso (sem símbolos em comum)")
    print("n    chamadas (ingênua)   n*n   tempo ingênua (s)   tempo PD (s)")
    for n in (6, 8, 10, 12, 14):
        a, b = "A" * n, "B" * n
        t0 = time.perf_counter()
        _, chamadas = lcs_ingenuo(a, b)
        ti = time.perf_counter() - t0
        tp = tempo(lambda: lcs(a, b), 5)
        res["ingenuo"].append({"n": n, "chamadas": chamadas, "tempo_ingenuo": ti, "tempo_pd": tp})
        print(f"{n:<4} {chamadas:<20} {n * n:<5} {ti:<19.4f} {tp:.6f}")

    # 5) Memória (pico da tabela)
    rng = random.Random(42)
    res["memoria"] = []
    print("\nMemória (pico, MB)")
    for n in (500, 1000, 2000):
        a, b = aleatoria(n, DNA, rng), aleatoria(n, DNA, rng)
        tracemalloc.start()
        lcs(a, b)
        pico = tracemalloc.get_traced_memory()[1] / 1e6
        tracemalloc.stop()
        res["memoria"].append({"n": n, "mb": pico})
        print(f"n={n:<5} {pico:.1f}")

    with open("resultados.json", "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
