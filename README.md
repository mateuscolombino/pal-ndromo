# pal-ndromo

Verificador de palíndromos em Python utilizando conceitos de **Álgebra Linear** com NumPy.

> **Nota:** Este projeto tem fins didáticos e não busca ser a forma mais otimizada de verificar palíndromos (complexidade de tempo e espaço $O(N^2)$ devido à matriz de transformação).

## Como funciona

1. A frase de entrada é normalizada (remoção de acentos, espaços e pontuação, mantendo apenas caracteres alfanuméricos em maiúsculo).
2. Cada caractere é convertido em seu código numérico, formando um vetor $\mathbf{v} \in \mathbb{R}^n$.
3. Constrói-se a matriz anti-diagonal $T$ de ordem $n \times n$ (identidade com colunas invertidas).
4. Se $T\mathbf{v} = \mathbf{v}$, então $\mathbf{v}$ é um **autovetor** de $T$ associado ao **autovalor** $\lambda = 1$ — ou seja, a entrada é um palíndromo.

## Como executar

```bash
pip install numpy
python palindromo.py
```

