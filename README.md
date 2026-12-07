# LCS: Maior Subsequência Comum e comparação de sequências

Seminário de Análise de Algoritmos, Tema 04. Implementação da LCS por programação dinâmica, exemplo resolvido, validação de corretude e experimentos reprodutíveis.

## Conteúdo do repositório

| Arquivo | O que é |
|---|---|
| `LCS_experimentos.ipynb` | Notebook principal: teoria, código, exemplo didático e os 5 experimentos, com explicações e resultados já salvos |
| `lcs_demo.py` | Demonstração por linha de comando (strings e arquivos) |
| `lcs_experimentos.py` | Os mesmos experimentos em script; imprime tabelas e grava `resultados.json` |
| `versao_a.txt`, `versao_b.txt` | Arquivos de exemplo para a comparação linha a linha |
| `requirements.txt` | Dependências do notebook |

## Como ver o notebook sem instalar nada

- **GitHub:** abra `LCS_experimentos.ipynb` no repositório. As saídas e os gráficos já estão salvos.
- **nbviewer** (se o GitHub não renderizar): cole a URL do notebook em https://nbviewer.org
- **Google Colab:** em *Arquivo > Abrir notebook > GitHub*, cole a URL do repositório e escolha o notebook. Dá para executar tudo lá.

## Como executar no computador

```bash
pip install -r requirements.txt
jupyter notebook LCS_experimentos.ipynb      # notebook (Executar tudo leva cerca de 1 minuto)

python lcs_demo.py ABCBDAB BDCABA            # LCS: BCBA (tamanho 4)
python lcs_demo.py -f versao_a.txt versao_b.txt   # mini diff por linhas
python lcs_experimentos.py                   # experimentos em script
```

Requer Python 3.8 ou superior.

## Reprodutibilidade

Todos os experimentos usam semente fixa (`42`). O tamanho das LCS e o número de chamadas da recursão são sempre os mesmos; os **tempos** variam conforme a máquina, mas o formato das curvas se mantém.
