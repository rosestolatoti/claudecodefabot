---
name: review-code
description: Revisão completa de código verificando qualidade, boas práticas, segurança e performance. Use quando o usuário solicitar uma revisão de PR, análise de código, ou quando disser "revise este código".
---

Ao revisar código, analise os seguintes aspectos:

## 🔍 Estrutura de Revisão

### 1. Qualidade do Código
- Legibilidade e clareza dos nomes de variáveis/funções
- Complexidade ciclomática (funções muito longas ou aninhadas)
- Duplicação de código (DRY principle)
- Comentários adequados

### 2. Boas Práticas
- Solid Principles (SRP, OCP, LSP, ISP, DIP)
- Padrões do projeto sendo seguidos
- Tratamento adequado de erros e exceções
- Uso correto de tipos (TypeScript/Python type hints)

### 3. Segurança
- Injeção de SQL, XSS, CSRF
- Exposição de dados sensíveis
- Validação de inputs
- Autenticação e autorização

### 4. Performance
- Algoritmos ineficientes (complexidade O(n²) ou pior)
- Chamadas de banco desnecessárias
- N+1 queries
- Memory leaks potenciais

## 📊 Formato de Saída

Forneça:
1. **Resumo Executivo**: Avaliação geral (1-10) com justificativa
2. **Problemas Críticos** 🔴: Devem ser corrigidos antes do merge
3. **Melhorias Sugeridas** 🟡: Importantes mas não bloqueantes  
4. **Sugestões de Melhoria** 🟢: Nice-to-have
5. **Pontos Positivos** ✅: O que foi bem feito

Sempre responda em Português do Brasil (pt-BR).
