<!--
AI_GUIDE_METADATA:
  version: 1.0
  role: prompt
  index: .meta/ai_index.json
  compatible_agents: [copilot, claude, codex]
-->

# PROMPT_GUIDE.md
<!-- v1.0 – Reusable AI prompt templates -->

## Purpose
Reusable prompt blueprints for AI assistants operating under `AGENT_GUIDE.md`.

---

### 1. Summarization
> **Goal:** Summarize main ideas in one file.  
> **Constraints:** Factual, concise.  
> **Output:** Markdown bullets.

### 2. Multi-file Overview
> **Goal:** List and describe `.md` docs in this repo.  
> **Constraints:** One line per file.  
> **Output:** Markdown list.

### 3. Classification
> **Goal:** Group files by theme.  
> **Output:**  
> | Category | Files | Notes |

### 4. Refactor Text
> **Goal:** Rewrite section for clarity.  
> **Constraints:** Keep technical accuracy.  
> **Output:** Improved Markdown text.

### 5. Verification
> **Goal:** Check compliance with `AGENT_GUIDE.md`.  
> **Output:**  
> ```
> ## Compliance Check
> - Safety rule: ✅
> - Review step: ⚠️ Missing
> ```

---

## Prompt Hygiene
Always define **Goal**, **Constraints**, **Output format**.  
Use “read-only” unless sandboxed.  
Restate context each turn for determinism.