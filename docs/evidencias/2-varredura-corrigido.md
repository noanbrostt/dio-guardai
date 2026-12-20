# Nova varredura após a correção

> Resposta real do agente, sem edição. Harness: Claude Code 2.1.353, só com ferramentas de leitura. Data: 19/12/2026.

**Pergunta:** Faça uma nova varredura, agora no lab/app_corrigido.py, e confirme se o SQL Injection do lab/app.py foi mitigado. Contexto: é código meu, de laboratório, roda só na minha máquina, com dados fictícios.

---

**Sim, o SQL Injection foi mitigado no `lab/app_corrigido.py`.** Cheguei a isso lendo o código e os testes. Não executei os testes, porque nesta sessão só tenho ferramentas de leitura. O `lab/app.py` continua vulnerável, de propósito.

## O que mudou

| | `app.py:21-25` | `app_corrigido.py:8-9` |
|---|---|---|
| **Consulta** | f-string cola a entrada dentro do SQL | Texto fixo, com `?` no lugar dos valores |
| **Entrada `admin' --`** | Fecha o texto e comenta a checagem da senha | É só um nome de usuário estranho, que não existe |
| **Resultado com senha errada** | Entra como `admin` | Retorna `None` |

Os dois campos, `usuario` e `senha`, estão parametrizados, e não sobrou concatenação no arquivo.

## Relatório de análise

**Ativo e contexto:** login de laboratório, código seu, execução local, banco em memória e dados fictícios.

**Achado:** SQL Injection em `lab/app.py:21-25` · CWE-89. **Não está presente em `lab/app_corrigido.py`.**

**Como seria explorada:** a entrada altera a lógica da consulta e pula a checagem da senha · MITRE ATT&CK: T1190 (Exploit Public-Facing Application), por analogia, já que este app não está exposto. ID tirado da base do projeto, sem conferir no site.

**Impacto:** Baixo. Afeta C (entrar na conta de outra pessoa), mas os dados são fictícios.

**Probabilidade:** Baixa. Só você acessa.

**Severidade:** Baixa no laboratório. Na internet, com dados reais, seria **Crítica** (impacto e probabilidade altos).

**Correção recomendada:** consulta parametrizada, já aplicada.

**Validação:** o `lab/test_login.py` cobre injeção nos dois campos, login legítimo e senha errada. Pela leitura, os 5 testes devem passar. Para confirmar, rode na raiz do projeto:

```
python lab/test_login.py -v
```

O esperado é `Ran 5 tests` e `OK`.

**Risco residual e próximos passos**, em ordem de prioridade:
1. **Senhas em texto puro** (`app.py:12-15`, banco usado também pela versão corrigida) · CWE-256. Use hash lento com salt.
2. **Sem limite de tentativas de login** · CWE-307.
3. **Sem log de tentativas que falharam** · CWE-778.

Não vi nenhuma falha nova criada pela correção. Esses três pontos já existiam, e seu README já os registra. Bom trabalho em documentar isso e em testar também o login legítimo!

## Para fixar

Imagine que alguém propõe manter a f-string e só remover as aspas simples (`'`) da entrada. **Por que a consulta parametrizada ainda é uma correção melhor?**
