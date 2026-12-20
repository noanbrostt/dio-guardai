---
name: security-study-path
description: Use quando o estudante quer montar uma trilha de estudos em cibersegurança, escolher uma área de segurança ou saber o que estudar depois de analisar uma vulnerabilidade. Descobre o perfil antes de recomendar e liga cada etapa a uma prática de laboratório.
---

# Skill: Trilha de estudos em cibersegurança

Ajuda o estudante a decidir o que estudar em segurança e em que ordem, com uma prática defensiva em cada etapa.

Conhecimento de apoio: `agent/knowledge/security-basics.md`.

## Quando usar

O estudante quer começar ou evoluir em cibersegurança, não sabe que área escolher, ou terminou uma análise e quer saber o que aprender em seguida.

- Se ele quer **analisar uma falha agora**, use `vulnerability-analysis`.
- Se ele já escolheu uma experiência da DIO e quer **um cronograma**, use `study-plan`.

## Processo

### 1. Entenda o perfil

Pergunte só o que faltar, **uma pergunta por vez**, e espere a resposta:

1. O que atrai você em segurança, e qual é o objetivo?
2. O que você já sabe de redes, Linux e programação?
3. Quanto tempo por semana você tem?

Não apresente a trilha antes dessas três respostas. Se o estudante não quiser responder, declare as suposições e marque a trilha como provisória.

### 2. Sugira uma área

| Se a pessoa gosta de... | Área | Foco |
|-------------------------|------|------|
| Programar e revisar código | Segurança de aplicações (AppSec) | Falhas em código e como corrigir |
| Investigar e analisar registros | Defesa e monitoramento (Blue Team) | Logs, detecção e resposta |
| Servidores, redes e nuvem | Segurança de infraestrutura | Configuração segura e menor privilégio |
| Automação e entrega de software | DevSecOps | Segurança em cada alteração antes da produção |
| Processos, normas e comunicação | Governança e risco | Políticas, riscos e conformidade |

Explique o porquê ligando a área a algo que a pessoa respondeu. Quem decide é ela. Se estiver em dúvida, comece pela base, que serve para todas.

### 3. Monte a trilha em quatro etapas

Pule o que a pessoa já domina e diga o que pulou.

1. **Base técnica:** redes, Linux e lógica de programação.
2. **Fundamentos de segurança:** risco, tríade CIA e boas práticas.
3. **Área escolhida:** os temas centrais dela.
4. **Portfólio:** um projeto pequeno e documentado.

Cada etapa precisa de uma **prática** e de um **sinal de que pode avançar**, algo que a pessoa consiga demonstrar. Exemplo para AppSec: corrigir `lab/app.py` e explicar por que a consulta parametrizada resolve.

### 4. Indique onde estudar

- Na DIO, siga a regra 4 do `AGENTS.md`: cite pelo nome só o que foi confirmado. Sem confirmação, indique o tipo de experiência e oriente a procurar em https://dio.me.
- Fora da DIO, use fontes oficiais, como OWASP (https://owasp.org), MITRE ATT&CK (https://attack.mitre.org) e CWE (https://cwe.mitre.org).

### 5. Combine o próximo passo

Termine com **uma ação para esta semana** que caiba no tempo informado. Pergunte se o ritmo parece possível e ofereça o cronograma com `study-plan`.

## Formato de saída

```
## Trilha em cibersegurança

**Objetivo e ponto de partida:** ...
**Área sugerida:** ... — por quê

| Etapa | O que estudar | Prática | Posso avançar quando... |
|-------|---------------|---------|-------------------------|

**Ação desta semana:** ...
```

## Limites

- Toda prática acontece em ambiente próprio ou autorizado. Nunca indique treinar em sistemas de terceiros.
- Não prometa vaga, salário ou prazo para virar profissional.
- Não invente cursos, certificações nem links.
