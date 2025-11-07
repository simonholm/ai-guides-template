<!--
AI_GUIDE_METADATA:
  version: 1.0
  role: agent
  index: .meta/ai_index.json
  compatible_agents: [copilot, claude, codex]
-->

# AGENT_GUIDE.md
<!-- v1.0 – Dual-use prompt and documentation -->

## Purpose
Defines how AI assistants and automation agents interact with this repository.  
Serves as both a **human guide** and **machine prompt**.

## Agent Overview
- **Primary role:** Organize, classify, and summarize local or synced files.  
- **Default mode:** Read-only.  
- **Typical environments:** Termux, WSL2, or local Linux/Windows.  
- **Supported assistants:** OpenAI Codex CLI, Claude MCP Desktop, GitHub Copilot Chat.  

## Core Behavior Rules
1. Safety first – start read-only.  
2. Transparency – visible prompts and outputs only.  
3. Verification – human review required before merge.  
4. Privacy – never include credentials or personal data.  
5. Persistence – archive previous versions in `.meta/agent-history/`.  
6. Explainability – include reasoning when output isn’t trivial.  

## Prompt Template
> **Goal:** [Describe task]  
> **Constraints:** read-only, factual.  
> **Output format:** [Markdown / plain text].  
> **Verification:** cross-check filenames and facts.

## Review Checklist
- [ ] Accurate  
- [ ] Privacy-safe  
- [ ] Markdown valid  
- [ ] Reviewed and approved  

## Maintenance
Re-evaluate quarterly or after major changes.  
Archive under `.meta/agent-history/AGENT_GUIDE_v*.md`.

## Attribution
Same license as repo. AI output = draft until reviewed.