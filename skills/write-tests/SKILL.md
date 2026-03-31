---
name: write-tests
description: Escreve testes abrangentes para o código. Use quando o usuário pedir para "escrever testes", "adicionar cobertura de testes", ou "criar testes unitários/de integração".
---

## 🧪 Estratégia de Testes

### Tipos de Testes a Criar
1. **Testes Unitários**: Função/método isolado
2. **Testes de Integração**: Múltiplos componentes juntos
3. **Testes de Borda**: Casos extremos e inputs inválidos
4. **Testes de Regressão**: Para bugs corrigidos

### Diretrizes
- Siga o padrão **AAA**: Arrange (preparar), Act (executar), Assert (verificar)
- Cada teste deve ter apenas uma responsabilidade
- Nomes descritivos: `deve_retornar_erro_quando_usuario_nao_encontrado`
- Use mocks/stubs para dependências externas (banco, APIs)
- Cubra: caminho feliz, casos de erro, casos de borda

### Framework por Linguagem
- **JavaScript/TypeScript**: Jest, Vitest
- **Python**: pytest
- **Java**: JUnit 5
- **Go**: testing nativo
- **PHP**: PHPUnit
- **Ruby**: RSpec

### Métricas de Cobertura
- Mínimo recomendado: **80% de cobertura**
- Foque em lógica de negócio crítica: 100%
- Não force cobertura em código trivial (getters/setters simples)

## 📊 Estrutura do Output
1. Testes completos e executáveis
2. Configuração necessária (mocks, fixtures)
3. Como executar os testes
4. O que cada grupo de testes verifica

Sempre responda em Português do Brasil (pt-BR) com comentários nos testes.
