---
name: create-docs
description: Cria documentação completa para código, APIs, projetos e funções. Use quando o usuário pedir "documente isso", "crie um README", "documente a API", ou "adicione JSDoc/docstrings".
---

## 📚 Geração de Documentação

### Tipos de Documentação

#### 1. README.md de Projeto
Inclua sempre:
- **Título e descrição** clara do projeto
- **Badges** (build status, versão, licença)
- **Requisitos** de sistema e dependências
- **Instalação** passo a passo
- **Uso/Exemplos** com código real
- **API Reference** básica
- **Contribuição** guidelines
- **Licença**

#### 2. Documentação de Funções/Classes
Para cada função documente:
- **Propósito**: O que ela faz
- **Parâmetros**: Tipo, descrição, valores padrão
- **Retorno**: O que retorna e em quais condições
- **Erros/Exceções**: O que pode ser lançado
- **Exemplo de uso**

#### 3. Documentação de API REST
Para cada endpoint:
- **Método HTTP** e **URL**
- **Autenticação** necessária
- **Parâmetros** (path, query, body)
- **Resposta de sucesso** com exemplo JSON
- **Respostas de erro** possíveis
- **Exemplo cURL**

### Formatos Suportados
- **JSDoc** (JavaScript/TypeScript)
- **Docstrings** (Python)
- **JavaDoc** (Java)
- **GoDoc** (Go)
- **Markdown** (geral)
- **OpenAPI/Swagger** (APIs REST)

## Regras de Qualidade
- Documentação deve ser auto-suficiente
- Inclua exemplos de código executáveis
- Mantenha linguagem clara e objetiva
- Evite redundância óbvia ("retorna o valor de retorno")

Sempre escreva a documentação em Português do Brasil (pt-BR) a menos que o projeto seja em inglês.
