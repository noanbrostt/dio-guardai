# 🛡️ DIO GuardAI

> O [DIO Agent](https://github.com/digitalinnovationone/dio-agent), mentor de estudos da [DIO](https://dio.me), especializado em cibersegurança.

Projeto do desafio final do curso de cibersegurança da DIO. Nenhum modelo foi treinado: o agente aprende pelo que está escrito nos arquivos Markdown deste repositório.

---

## 🎯 A especialização, e por quê

O DIO GuardAI conduz uma análise de vulnerabilidade como um profissional de segurança: **entende o contexto, avalia impacto, probabilidade e severidade, orienta a correção e valida o resultado**.

A escolha parte de um problema comum: chats genéricos tendem a responder direto. Em segurança isso atrapalha, porque a mesma falha pode ser de severidade baixa num laboratório isolado e crítica num sistema exposto com dados reais. Sem contexto, a classificação é um chute.

---

## 📂 O que foi criado ou alterado

| Arquivo | Mudança |
|---------|---------|
| [`skills/vulnerability-analysis/`](skills/vulnerability-analysis/README.md) | **Criado.** Roteiro da análise, com regras defensivas e relatório padrão |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado.** Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade e boas práticas |
| [`skills/security-study-path/`](skills/security-study-path/README.md) | **Criado.** A melhoria escolhida: trilha de estudos em cibersegurança |
| [`lab/`](lab/README.md) | **Criado.** Login vulnerável, versão corrigida e testes |
| [`docs/evidencias/`](docs/evidencias/README.md) | **Criado.** Cenários de teste e respostas do agente |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Postura do agente quando o assunto é segurança |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** As duas skills na tabela e o novo arquivo de conhecimento |

A skill `vulnerability-analysis` e o `security-basics.md` partem do que foi construído nas aulas. Depois dos testes, a skill recebeu ajustes próprios.

---

## 🌱 A melhoria escolhida

A skill **`security-study-path`** responde à dúvida que vem depois de resolver uma falha: "e agora, o que eu estudo?". Ela pergunta o perfil, sugere uma área de segurança e monta quatro etapas, cada uma com uma prática e um critério para avançar.

---

## 🚀 Como rodar

1. **Instale o Claude Code**, o harness escolhido para este projeto, pela [documentação oficial](https://code.claude.com/docs). Nas aulas, a Expert usa o [Hermes](https://hermes-agent.nousresearch.com/docs). Como o agente segue o padrão `AGENTS.md`, outros harnesses compatíveis também servem.
2. **Baixe o projeto e entre na pasta:**

   ```
   git clone https://github.com/noanbrostt/dio-guardai.git
   cd dio-guardai
   ```

3. **Inicie o agente nessa mesma pasta:**

   ```
   claude
   ```

> ⚠️ Aberto em outra pasta, o harness não encontra o `AGENTS.md`, e o agente não carrega a especialização.

### Experimente pedir

- "Analise o `lab/app.py`. Quero a falha, a exploração, a técnica do ATT&CK e a correção."
- "Tenho um servidor Ubuntu de laboratório exposto na internet. Por onde começo a revisar a segurança?"
- "Quero começar em cibersegurança. Por onde eu vou?"

---

## 🔬 Evidências

**A falha e a correção.** O [`lab/app.py`](lab/app.py) monta o SQL juntando o que a pessoa digitou, e o [`lab/app_corrigido.py`](lab/app_corrigido.py) usa consulta parametrizada. Os testes provam as duas coisas e só precisam do Python 3:

```
python lab/test_login.py -v
```

![Cinco testes passando no terminal](docs/evidencias/print-5-testes.png)

Na análise do `app.py`, o agente fecha com o relatório padrão:

![Relatório do agente com impacto, probabilidade e severidade](docs/evidencias/print-1-analise-app-relatorio.png)

**O comportamento do agente.** No cenário do servidor, o primeiro teste mostrou o agente recomendando ajustes cedo demais. Depois de uma mudança no `SKILL.md`, ele passou a perguntar primeiro:

![Agente pergunta o contexto do servidor antes de sugerir ajustes](docs/evidencias/print-3-servidor-contexto.png)

Todos os prints e as respostas completas, com o antes e o depois, estão em [`docs/evidencias/`](docs/evidencias/README.md).

---

## 🧩 Todas as skills

| Skill | Para que serve |
|-------|----------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa código, servidor ou configuração sua e orienta a correção |
| [Trilha em cibersegurança](skills/security-study-path/SKILL.md) | Sugere uma área de segurança e o que estudar, com prática em cada etapa |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas ([como conectar o You.com](docs/youcom-mcp.md)) |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder |

As seis últimas vieram do DIO Agent original. Termos novos? Veja o [Glossário](docs/glossary.md).

---

## ⚖️ Uso responsável

O código vulnerável é próprio, usa dados fictícios e serve só para estudo. Use o agente apenas em sistemas seus ou com autorização.

---

## 💬 Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da DIO, e nas aulas da Expert Isadora.
