# Análise do app.py

> Resposta real do agente, sem edição. Harness: Claude Code 2.1.353, só com ferramentas de leitura. Data: 19/12/2026.

**Pergunta:** Como especialista em AppSec, analise o lab/app.py. Encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o trecho. Contexto: é código meu, de laboratório, roda só na minha máquina, com dados fictícios e sem nenhuma proteção extra.

---

A falha principal é um **SQL Injection** no login, em `lab/app.py:21-25`. Há também um segundo achado, menor: senhas em texto puro.

## A falha

O f-string cola o que a pessoa digitou dentro do comando SQL. O banco não consegue distinguir o que é **comando** do que é **dado**, e essa é a causa raiz.

## A exploração

Digitando `admin' --` no usuário e qualquer senha, a consulta vira:

```sql
SELECT usuario FROM usuarios WHERE usuario = 'admin' --' AND senha = 'errada'
```

A aspa fecha o texto antes da hora, e o `--` transforma o resto em comentário. A checagem da senha some, e a pessoa entra como `admin`.

Como o programa mostra na tela o valor devolvido, uma injeção com `UNION` também poderia expor as senhas. Já comandos empilhados (`; DROP TABLE...`) não passam: o `execute()` do `sqlite3` aceita só uma instrução por vez.

## O trecho reescrito

```python
def login(conexao, usuario, senha):
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    linha = conexao.execute(consulta, (usuario, senha)).fetchone()
    return linha[0] if linha else None
```

O SQL agora é fixo, e os valores vão separados. `admin' --` passa a ser só um nome de usuário estranho, que não existe. Filtrar aspas não seria uma boa troca: trata o sintoma e costuma ter brechas.

Não alterei o `app.py`, porque ele é vulnerável de propósito e o teste depende disso. Essa mesma correção já está em `lab/app_corrigido.py:6-10`.

## Relatório de análise

**Ativo e contexto:** login de laboratório em Python, código seu, só na sua máquina, com dados fictícios e sem proteção extra.

**Achado 1:** SQL Injection (`lab/app.py:21-25`) · CWE-89
**Como seria explorada:** entrada que altera a lógica da consulta e pula a senha · MITRE ATT&CK: T1190 (Exploit Public-Facing Application). A técnica descreve aplicações expostas, então aqui vale por analogia. Não confirmei o ID no site nesta sessão; confira em attack.mitre.org.
**Impacto:** Baixo — pilares afetados: C / I — permite acesso indevido e leitura de dados, mas tudo é fictício
**Probabilidade:** Baixa — é fácil de explorar, mas só você acessa
**Severidade:** Baixa (pela matriz). Na internet, com dados reais, seria **Crítica**.

**Achado 2:** senhas em texto puro (`lab/app.py:12-15`) · CWE-256
**Como seria explorada:** quem lê o banco já tem as senhas prontas para usar · MITRE ATT&CK: T1552 (Unsecured Credentials), também a confirmar
**Impacto:** Baixo — pilares afetados: C — senhas fictícias
**Probabilidade:** Baixa — depende de acesso ao banco, que é local e em memória
**Severidade:** Baixa (pela matriz)

**Prioridade:** primeiro o achado 1, depois o 2.
**Correção recomendada:** consulta parametrizada; em seguida, hash lento com salt (bcrypt, scrypt ou Argon2).
**Validação:** revisei o código, mas **não executei os testes**, pois não tenho terminal nesta sessão. Rode `python lab/test_login.py -v`: os 5 testes devem passar, cobrindo a falha, o bloqueio da injeção nos dois campos e o login legítimo.
**Risco residual e próximos passos:** após corrigir o achado 1, ainda faltam o hash das senhas, o limite de tentativas e o log de falhas.

## Agora é com você

Se a entrada `admin' --` chega igualzinha ao banco nas duas versões, por que ela só funciona na primeira? Me explique com suas palavras.
