import unicodedata
import numpy as np


def matriz_anti_diagonal(tamanho: int) -> np.ndarray:
    """Cria uma matriz de transformação linear que inverte a ordem do vetor."""
    matriz_identidade = np.eye(tamanho, dtype=int)
    return np.fliplr(matriz_identidade)


def normalizar_frase(frase: str) -> str:
    """Remove acentos, espaços e pontuação, mantendo apenas caracteres alfanuméricos em maiúsculo."""
    sem_acentos = "".join(
        ch for ch in unicodedata.normalize("NFKD", frase) if not unicodedata.combining(ch)
    )
    return "".join(ch for ch in sem_acentos if ch.isalnum()).upper()


def palavra_vetor(palavra: str) -> np.ndarray:
    """Converte cada caractere da string para seu código numérico em um vetor NumPy."""
    return np.array([ord(letra) for letra in palavra], dtype=int)


def eh_palindromo(frase: str, verbose: bool = False) -> bool:
    """Verifica se a frase é um palíndromo testando se T(v) = 1*v em R^n."""
    palavra_normalizada = normalizar_frase(frase)
    tamanho = len(palavra_normalizada)

    if tamanho == 0:
        if verbose:
            print("Entrada vazia ou sem caracteres alfanuméricos válidos.")
        return False

    if verbose:
        print(f"O computador vai testar: '{palavra_normalizada}' no espaço vetorial R^{tamanho}")

    matriz_t = matriz_anti_diagonal(tamanho)
    vetor_v = palavra_vetor(palavra_normalizada)
    vetor_refletido = matriz_t @ vetor_v

    return bool(np.array_equal(vetor_refletido, vetor_v))


if __name__ == "__main__":
    frase = input("Digite uma palavra ou frase: ")
    if eh_palindromo(frase, verbose=True):
        print(f"A entrada '{frase}' é um palíndromo!")
        print("Ele é um Autovetor associado ao autovalor λ = 1.")
    else:
        print(f"A entrada '{frase}' não é um palíndromo.")
        print("T(v) gerou um vetor que aponta pra outra direção no espaço.")
