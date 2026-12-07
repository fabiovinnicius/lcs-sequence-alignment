#!/usr/bin/env python3
"""Demonstração da LCS (Tema 04).

Uso:
  python lcs_demo.py ABCBDAB BDCABA                    # duas strings
  python lcs_demo.py -f versao_a.txt versao_b.txt      # dois arquivos (por linhas)
"""
import sys


def lcs_pares(a, b):
    """Devolve a lista de pares (i, j) de posições que formam uma LCS de a e b."""
    m, n = len(a), len(b)
    L = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])
    i, j, pares = m, n, []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            pares.append((i - 1, j - 1))
            i -= 1
            j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return pares[::-1]


def lcs(a, b):
    return "".join(a[i] for i, _ in lcs_pares(a, b))


def diff(linhas_a, linhas_b):
    """Mini diff: o que não está na LCS das linhas foi removido (-) ou adicionado (+)."""
    saida, pi, pj = [], 0, 0
    for i, j in lcs_pares(linhas_a, linhas_b) + [(len(linhas_a), len(linhas_b))]:
        saida += ["- " + l for l in linhas_a[pi:i]]
        saida += ["+ " + l for l in linhas_b[pj:j]]
        if i < len(linhas_a):
            saida.append("  " + linhas_a[i])
        pi, pj = i + 1, j + 1
    return saida


def main(argv):
    if len(argv) == 2 and argv[0] != "-f":
        s = lcs(argv[0], argv[1])
        print(f"LCS: {s} (tamanho {len(s)})")
    elif len(argv) == 3 and argv[0] == "-f":
        ler = lambda p: open(p, encoding="utf-8").read().splitlines()
        a, b = ler(argv[1]), ler(argv[2])
        print("\n".join(diff(a, b)))
        print(f"\nLinhas em comum (LCS): {len(lcs_pares(a, b))}")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
