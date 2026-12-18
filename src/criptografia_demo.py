"""Exercício de criptografia legítima com uma mensagem fixa em memória.

Não recebe caminhos, não abre arquivos, não cifra dados do usuário
e não grava ou compartilha a chave.
"""
from cryptography.fernet import Fernet, InvalidToken


def demonstrar():
    mensagem = b"EXEMPLO EDUCACIONAL - DADO FICTICIO"
    fernet = Fernet(Fernet.generate_key())
    token = fernet.encrypt(mensagem)
    recuperada = fernet.decrypt(token)
    try:
        Fernet(Fernet.generate_key()).decrypt(token)
    except InvalidToken:
        chave_incorreta_rejeitada = True
    else:
        chave_incorreta_rejeitada = False
    return {
        "mensagem_cifrada_diferente": token != mensagem,
        "mensagem_recuperada": recuperada == mensagem,
        "chave_incorreta_rejeitada": chave_incorreta_rejeitada,
    }


if __name__ == "__main__":
    for nome, resultado in demonstrar().items():
        print(f"{nome}: {'OK' if resultado else 'FALHA'}")
