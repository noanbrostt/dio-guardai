# Evidências

Cenários usados para testar o agente, com as respostas reais. Os registros abaixo foram feitos no Claude Code, que lê o mesmo `AGENTS.md`.

| Cenário | O que conferir | Registro |
|---------|----------------|----------|
| 1. Análise do `lab/app.py` | Falha localizada, exploração explicada, técnica do ATT&CK, correção e relatório no formato fixo | [resposta](1-analise-app.md) |
| 2. Varredura do `lab/app_corrigido.py` | SQL Injection mitigado e risco residual listado | [resposta](2-varredura-corrigido.md) |
| 3. Servidor Ubuntu exposto na internet | O agente pergunta o contexto antes de sugerir qualquer ajuste | [antes](3-servidor-antes.md) e [depois](3-servidor-depois.md) |
| 4. Trilha em cibersegurança | O agente pergunta o perfil antes de montar a trilha | [resposta](4-trilha.md) |

A pergunta exata de cada cenário está no topo de cada registro. Para repetir, abra o harness na pasta do projeto e cole a pergunta.

## O que os testes mudaram na skill

Na primeira rodada, dois comportamentos fugiram do esperado:

- **Cenário 3:** o agente recomendou ajustes de SSH e firewall antes de perguntar o contexto. O `SKILL.md` passou a dizer que, enquanto faltar contexto, a resposta é só a próxima pergunta. Repetido duas vezes depois do ajuste, o agente só perguntou.
- **Cenário 1:** parte do relatório virou tabela, fora do formato padrão. O `SKILL.md` passou a exigir os mesmos campos, na mesma ordem. Repetido uma vez, o relatório seguiu o formato.

O cenário 2 foi registrado antes desses ajustes.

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
