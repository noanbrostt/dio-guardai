"""Versão corrigida do login de lab/app.py: a consulta agora é parametrizada."""

from app import criar_banco


def login(conexao, usuario, senha):
    # Os "?" mantêm a entrada como dado: ela nunca vira parte do comando SQL.
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    linha = conexao.execute(consulta, (usuario, senha)).fetchone()
    return linha[0] if linha else None


if __name__ == "__main__":
    logado = login(criar_banco(), input("Usuário: "), input("Senha: "))
    print(f"Bem-vindo(a), {logado}!" if logado else "Usuário ou senha inválidos.")
