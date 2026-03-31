---
name: models
description: Exibe o menu interativo de seleção de LLMs (Modelos Locais e APIs Gratuitas). Use quando o usuário quiser trocar o "cérebro" da tarefa ou ver as opções disponíveis (como no OpenCode).
---

## 🧠 Menu de Super Modelos (MCP)

Atualmente estou conectado aos seguintes "sub-agentes" que posso usar para tarefas específicas:

### 🏠 Modelos Locais (Ollama) - Grátis e Privado
1. **Qwen 2.5:7b** 🏮 (O mais rápido e leve, ótimo para resumo e chat rápido)
2. **Llava:7b** 🖼️ (Bom para visão e análise de imagem local)

*Como usar*: Peça por exemplo: "/ollama execute esta tarefa usando qwen2.5:7b" ou "Pergunte ao Qwen o que ele acha deste código".

### ✨ APIs Gratuitas (Nuvem)
3. **Google Gemini 1.5 Flash/Pro** 🌌 (Extremo contexto, gratuito via Google AI Studio)
   - Status: Precisa da chave `GOOGLE_API_KEY` se ainda não configurada.

### 🤖 Modelo Principal (Brain)
4. **Claude 3.7 Sonnet** 🧊 (O cérebro atual orquestrando tudo com máxima inteligência)

---

## 🔄 Como mudar o Agente?

No Claude Code, para trocar de LLM, você simplesmente me dá a instrução:
- "Claude, use o **Qwen** local para revisar este arquivo."
- "Pergunte ao **Gemini** sobre o limite de contexto desta função."
- "Mude para o **Llava** para olhar esse screenshot."

### 💡 Dica de Ouro:
O Claude 3.7 (eu) age como seu **Gerente de Projetos** e os outros modelos como **Especialistas**. Você não precisa "parar" um para usar o outro. Eu posso pedir para o Qwen fazer uma tarefa em background enquanto continuo conversando com você!

---
Qual modelo você gostaria de testar agora?
