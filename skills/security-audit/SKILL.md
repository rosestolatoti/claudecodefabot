---
name: security-audit
description: Realiza auditoria de segurança no código identificando vulnerabilidades. Use quando o usuário pedir "verifique a segurança", "audite o código", "procure vulnerabilidades", ou antes de lançar em produção.
---

## 🔐 Auditoria de Segurança

### OWASP Top 10 - Checklist
Verifique cada item abaixo:

#### 1. Injeção (SQL, NoSQL, LDAP, OS Command)
- [ ] Inputs são validados e sanitizados?
- [ ] Queries parametrizadas estão sendo usadas?
- [ ] ORM está sendo usado corretamente?
- [ ] Funções exec/eval são usadas com dados do usuário?

#### 2. Autenticação e Sessão
- [ ] Senhas são hasheadas com bcrypt/argon2?
- [ ] JWTs são validados corretamente (algoritmo, expiração)?
- [ ] Sessões expiram adequadamente?
- [ ] Implementação de rate limiting em login?

#### 3. Exposição de Dados Sensíveis
- [ ] Dados sensíveis em logs?
- [ ] Senhas/chaves hardcoded no código?
- [ ] Variáveis de ambiente protegidas?
- [ ] HTTPS obrigatório?
- [ ] Respostas de API expõem dados desnecessários?

#### 4. XXE e SSRF
- [ ] Processamento de XML com entidades externas desabilitado?
- [ ] URLs fornecidas pelo usuário são validadas?

#### 5. Controle de Acesso
- [ ] Autorização verificada em cada endpoint?
- [ ] Princípio do menor privilégio aplicado?
- [ ] IDOR (Insecure Direct Object References) protegidos?

#### 6. Configuração de Segurança
- [ ] Headers de segurança configurados (CORS, CSP, HSTS)?
- [ ] Modo debug desabilitado em produção?
- [ ] Error messages não revelam detalhes internos?

#### 7. XSS (Cross-Site Scripting)
- [ ] Output é encodado/escapado?
- [ ] Content Security Policy implementada?
- [ ] Inputs do usuário não são inseridos diretamente no DOM?

#### 8. Deserialização Insegura
- [ ] Dados serializados são validados antes de deserializar?

#### 9. Componentes Vulneráveis
- [ ] Dependências desatualizadas? (run: npm audit, pip check)
- [ ] Versões com CVEs conhecidos?

#### 10. Logging e Monitoramento
- [ ] Eventos de segurança são logados?
- [ ] Logs não contêm dados sensíveis?

## 📊 Formato de Relatório
1. **Nível Crítico** 🔴 (CVSSv3 >= 7.0): Corrija imediatamente
2. **Alto** 🟠 (CVSSv3 5.0-6.9): Corrija antes de produção
3. **Médio** 🟡 (CVSSv3 3.0-4.9): Corrija no próximo sprint
4. **Baixo** 🟢 (CVSSv3 < 3.0): Corrija quando possível
5. **Informacional** ℹ️: Considere para melhoria

Para cada vulnerabilidade inclua: descrição, impacto, prova de conceito e remediação.

Sempre responda em Português do Brasil (pt-BR).
