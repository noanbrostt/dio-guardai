# Laboratório: SQL Injection num login

Código próprio, com dados fictícios e banco em memória. Nada aqui acessa a rede.

| Arquivo | O que é |
|---------|---------|
| [`app.py`](app.py) | Login **vulnerável de propósito**: monta o SQL juntando o que a pessoa digitou |
| [`app_corrigido.py`](app_corrigido.py) | O mesmo login com consulta parametrizada |
| [`test_login.py`](test_login.py) | Testes que provam a falha e a correção |

## Como rodar

Precisa só do Python 3, sem instalar pacotes. Na raiz do projeto:

```
python lab/app.py
python lab/test_login.py -v
```

## O que ainda falta na versão corrigida

A correção resolve o SQL Injection, e só ele. Continuam como risco residual:

- as senhas estão em texto puro, e deveriam usar hash lento com salt;
- não há limite de tentativas de login;
- não há registro (log) de tentativas que falharam.

São bons próximos casos para analisar com o agente.
