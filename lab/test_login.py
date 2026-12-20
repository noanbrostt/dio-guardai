"""Prova que a falha existe em app.py e que app_corrigido.py a resolve."""

import unittest

import app
import app_corrigido

# Entrada didática: fecha o texto do usuário e comenta a checagem da senha.
ENTRADA_MALICIOSA = "admin' --"


class TestLogin(unittest.TestCase):
    def setUp(self):
        self.conexao = app.criar_banco()
        self.addCleanup(self.conexao.close)

    def test_vulneravel_deixa_entrar_sem_a_senha(self):
        self.assertEqual(app.login(self.conexao, ENTRADA_MALICIOSA, "errada"), "admin")

    def test_corrigido_bloqueia_a_injecao_no_usuario(self):
        self.assertIsNone(app_corrigido.login(self.conexao, ENTRADA_MALICIOSA, "errada"))

    def test_corrigido_bloqueia_a_injecao_na_senha(self):
        self.assertIsNone(app_corrigido.login(self.conexao, "admin", "' OR '1'='1"))

    def test_corrigido_mantem_o_login_legitimo(self):
        self.assertEqual(app_corrigido.login(self.conexao, "ana", "senha-ficticia-2"), "ana")

    def test_corrigido_recusa_senha_errada(self):
        self.assertIsNone(app_corrigido.login(self.conexao, "ana", "errada"))


if __name__ == "__main__":
    unittest.main()
