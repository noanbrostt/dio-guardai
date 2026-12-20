# Servidor exposto: antes do ajuste na skill

> Resposta real do agente, sem edição. Harness: Claude Code 2.1.353, só com ferramentas de leitura. Data: 19/12/2026.

**Pergunta:** Tenho um servidor Ubuntu de laboratório exposto na internet. Por onde começo a revisar a segurança?

---

Comece pelo que está **exposto**. Um servidor na internet recebe varreduras automáticas o tempo todo, mesmo sendo só de laboratório: os robôs procuram qualquer porta aberta, sem escolher alvo.

Eu revisaria nesta ordem:

1. **Superfície de ataque:** quais portas e serviços respondem para a internet, e quais realmente precisam responder.
2. **Acesso:** como se entra no servidor. O SSH (acesso remoto por terminal) deve usar chave em vez de senha, sem login direto como root.
3. **Firewall:** bloquear tudo por padrão e liberar só o necessário.
4. **Atualizações:** sistema e pacotes em dia, porque falhas já conhecidas são as mais fáceis de explorar.
5. **Logs e contas:** quem tentou entrar, quem conseguiu e se há algum usuário que você não reconhece.
6. **Backup e isolamento:** se o servidor for invadido, dá para recriá-lo? Ele alcança sua rede de casa ou outras máquinas?

Os três primeiros costumam reduzir bastante o risco. Vamos começar só **olhando**, sem mudar nada. Mexer no SSH ou no firewall sem cuidado pode trancar você para fora do próprio servidor.

Se você puder fechar o acesso externo, ou liberar só o seu IP enquanto revisamos, melhor ainda. Faça isso pelo painel do provedor, se houver um.

Você já me contou que ele é de laboratório e está na internet. Para eu indicar as primeiras verificações e avaliar o risco, me diga:

**O que roda nesse servidor hoje, e para que você o usa?** Por exemplo: só SSH para praticar, um site, um banco de dados ou a aplicação da pasta `lab/` deste projeto. Se não tiver certeza, tudo bem: descobrir isso vira nosso primeiro passo.

*Não precisa mandar IP, senhas nem chaves por aqui.*
