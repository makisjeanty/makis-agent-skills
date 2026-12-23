# Master Communication & Consultative Sales Playbook

## 1. Technical-to-Business Translation Table

| Technical Finding | Executive / Business Framing |
|---|---|
| Missing webhook HMAC validation or idempotency | Risk of fake payment confirmations or duplicate orders/charges requiring manual refund work |
| Legacy PHP flow with zero automated tests | Every small change carries high risk of breaking checkout/login silently in production |
| SQL N+1 queries / missing indexes | Pages slow down under real traffic, hurting conversion and increasing server cost |
| Hardcoded credentials / missing authorization check (IDOR) | Risk of unauthorized access to customer/financial data and reputational/LGPD exposure |
| Unclear deploy / no rollback plan | If a release fails, recovery depends on manual firefighting and extended downtime |

## 2. Scoped Proposal Template (Diagnostic or Execution)

```markdown
# Proposta — <Nome Claro do Escopo>

## 1. Contexto e Objetivo
Resumo em 2–3 frases do problema atual e do resultado concreto esperado.

## 2. O que está incluído (Escopo Fechado)
- Entregável 1 (artefato tangível e verificável)
- Entregável 2
- Reunião de encerramento (ex.: 30 min para alinhamento e próximos passos)

## 3. O que NÃO está incluído (Limites Explícitos)
- Alterações em produção, deploy ou gestão de infraestrutura (salvo se contratado na etapa seguinte)
- Custos de terceiros (provedores, APIs, licenças)
- Novas funcionalidades fora do fluxo acordado

## 4. Pré-requisitos do Cliente
- Acesso de leitura ao repositório / cópia de desenvolvimento
- Definição de um responsável para validar regras de negócio

## 5. Prazo, Investimento e Condições
- Prazo estimado: <X dias úteis após recebimento dos acessos>
- Investimento: R$ <valor> (<condição de pagamento>)
- Validade da proposta: <X dias>

## 6. Próximo Passo
Responda confirmando o escopo e enviando os acessos para agendarmos o início.
```

## 3. Executive Update Template (WhatsApp / Email)

Keep client updates under 12 lines:
1. **Decisão / Status em 1 linha:** o que está funcionando, bloqueado ou concluído.
2. **O que foi comprovado:** 2–3 fatos objetivos (sem jargão).
3. **O que ainda depende de validação / decisão externa:** transparência total.
4. **Próximo passo único:** o que precisa ser aprovado ou feito agora.

## 4. 30-Minute Consultative Call Structure

1. **Contexto (5 min):** confirmar a dor real e o fluxo crítico que mais pesa hoje.
2. **Evidências & Riscos (10 min):** apresentar os 3 principais pontos encontrados em ordem de impacto no negócio.
3. **Plano Seguro (10 min):** explicar a menor primeira entrega segura (diagnóstico ou fase 1 com testes) e o que fica de fora.
4. **Alinhamento & Próximo Passo (5 min):** confirmar dúvidas, critérios de aceite e data de início.

## 5. Honest Objection-Handling Guide

| Objection | Calm, Evidence-Backed Response |
|---|---|
| *"Está funcionando assim hoje, por que mexer?"* | "Concordo em não mexer sem necessidade. O diagnóstico existe justamente para mapear onde há risco real (ex.: perda de pedido ou falha silenciosa) antes de decidir se vale investir em correção." |
| *"Está caro / não temos orçamento agora"* | "Podemos reduzir o escopo para um único fluxo crítico com entrega fechada e valor menor — sem comprometer o rigor técnico, apenas focando no ponto de maior risco primeiro." |
| *"Precisamos disso para amanhã com tudo refeito"* | "Consigo entregar rápido se reduzirmos o escopo para a fatia mais urgente com teste de segurança. Refazer tudo correndo sem teste costuma gerar mais retrabalho e parada em produção." |
| *"Já tivemos má experiência com consultoria que só entregou slide"* | "Por isso o entregável aqui é reproduzível: evidências diretas do código, comandos verificáveis, riscos priorizados e um plano concreto de teste — nada genérico." |
