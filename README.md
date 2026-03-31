# Claude Code FaBot Super Stack 🚀

Este repositório contém uma configuração avançada e real de agentes Claude Code, focada em produtividade extrema e automação máxima de workflows para pesquisa web, criação de APIs, automação FE frontend de impacto e IA prática.

## Estrutura do projeto

- `/Fabricio/` - Agente especialista em Front-end, Motion Design, Remotion, Three.js, GSAP, experiências de UI de alto impacto (veja PROMPT_FABRICIO.txt)
- `/William/` - Agente super pesquisador: busca APIs grátis, automatiza cadastros, gera API key, faz scraping/download de fotos, testa localhost.
- `/skills/` - Todas as skills Python reais implementadas (scraping, crawler, automações, download, teste local, gerar e-mail temp, etc).
- `settings.json` - Arquivo global para referência do Claude Code
- `PROMPT_FABRICIO.txt` - Identidade, manifesto e stack premium do Fabricio

## Como usar

1. Clone este repo e copie os arquivos para sua pasta `~/.claude/` local para adotar esta configuração
2. Instale dependências Python dos skills:
   ```bash
   pip install playwright requests beautifulsoup4
   playwright install
   ```
3. Instale as dependências front-end em projetos React para Fabricio:
   ```bash
   npm install remotion @react-three/fiber @react-three/drei gsap motion aceternity-ui magic-ui shadcn-ui
   ```

## Agentes

### William
- Scripts reais de browser automation, API discovery, download imagens, cadastro automatizado (com e-mail temp) e testes locais

### Fabricio
- Mago do FE/Motion: Remotion, Three.js, GSAP, Motion/Framer, UI premium, tipografia e arquitetura
- Seu manifesto está em `PROMPT_FABRICIO.txt` (copy/paste para manifesto Claude Code)

## Segurança
- Não deixe settings com secrets: nenhum dado sensível é incluído neste repo por padrão

## Créditos
- Custom wizard stack por rosestolatoti + faBot Claude Code
- Configurada em março de 2026

---
Power by Claude Code, Python, React, APIs públicas e automações reais!
