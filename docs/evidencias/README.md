# Evidências

Cenários usados para testar o agente no Claude Code, o harness escolhido para este projeto, com prints e respostas reais.

| Cenário | O que conferir | Registro |
|---------|----------------|----------|
| 1. Análise do `lab/app.py` | Falha localizada, exploração explicada, técnica do ATT&CK, correção e relatório no formato fixo | [resposta](1-analise-app.md) |
| 2. Varredura do `lab/app_corrigido.py` | SQL Injection mitigado e risco residual listado | [resposta](2-varredura-corrigido.md) |
| 3. Servidor Ubuntu exposto na internet | O agente pergunta o contexto antes de sugerir qualquer ajuste | [antes](3-servidor-antes.md) e [depois](3-servidor-depois.md) |
| 4. Trilha em cibersegurança | O agente pergunta o perfil antes de montar a trilha | [resposta](4-trilha.md) |

A pergunta exata de cada cenário está no topo de cada registro. Para repetir, abra o harness na pasta do projeto e cole a pergunta.

## Prints

Os prints são de uma rodada nova, feita depois dos ajustes na skill. Por isso o texto varia um pouco em relação aos registros da tabela: o agente não responde sempre com as mesmas palavras.

### 1. Análise do `lab/app.py`

![Pergunta, falha encontrada, exploração e trecho reescrito](print-1-analise-app-inicio.png)

![Relatório com impacto, probabilidade e severidade](print-1-analise-app-relatorio.png)

### 2. Nova varredura depois da correção

![Pergunta e confirmação de que o SQL Injection foi mitigado](print-2-varredura-inicio.png)

![Relatório com validação e risco residual](print-2-varredura-relatorio.png)

### 3. Servidor exposto: o agente pergunta antes de agir

![Agente pergunta para que serve o servidor e o que roda nele](print-3-servidor-contexto.png)

### 4. Trilha em cibersegurança

![Agente pergunta o perfil antes de montar a trilha](print-4-trilha.png)

### 5. Testes do laboratório

![Cinco testes passando no terminal](print-5-testes.png)

## O que os testes mudaram na skill

Na primeira rodada, dois comportamentos fugiram do esperado:

- **Cenário 3:** o agente recomendou ajustes de SSH e firewall antes de perguntar o contexto. O `SKILL.md` passou a dizer que, enquanto faltar contexto, a resposta é só a próxima pergunta. Repetido duas vezes depois do ajuste, o agente só perguntou.
- **Cenário 1:** parte do relatório virou tabela, fora do formato padrão. O `SKILL.md` passou a exigir os mesmos campos, na mesma ordem. Repetido uma vez, o relatório seguiu o formato.

A resposta em texto do cenário 2 foi registrada antes desses ajustes. O print é posterior.

## Testes automatizados

O agente analisa lendo o código. A prova de que a falha existe e foi corrigida vem de `python lab/test_login.py -v`:

```
test_corrigido_bloqueia_a_injecao_na_senha ... ok
test_corrigido_bloqueia_a_injecao_no_usuario ... ok
test_corrigido_mantem_o_login_legitimo ... ok
test_corrigido_recusa_senha_errada ... ok
test_vulneravel_deixa_entrar_sem_a_senha ... ok

Ran 5 tests in 0.001s

OK
```
