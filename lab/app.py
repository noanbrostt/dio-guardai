"""Login de laboratório VULNERÁVEL de propósito. Não use em produção.

Serve para praticar a skill vulnerability-analysis. Usa só a biblioteca padrão
do Python e um banco em memória, com dados fictícios.
"""

import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (usuario TEXT PRIMARY KEY, senha TEXT)")
    conexao.executemany(
        "INSERT INTO usuarios VALUES (?, ?)",
        [("admin", "senha-ficticia-1"), ("ana", "senha-ficticia-2")],
    )
    return conexao


def login(conexao, usuario, senha):
    consulta = (
        "SELECT usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    linha = conexao.execute(consulta).fetchone()
    return linha[0] if linha else None


if __name__ == "__main__":
    logado = login(criar_banco(), input("Usuário: "), input("Senha: "))
    print(f"Bem-vindo(a), {logado}!" if logado else "Usuário ou senha inválidos.")
