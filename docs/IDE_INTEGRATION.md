# Rico AI in VS Code

This repository includes the Rico AI research/code-analysis skill for supported VS Code agent harnesses.

## Included integration files

- `.agents/skills/rico-research/SKILL.md`: project skill for OpenAI Codex and compatible Agent Skills clients.
- `.github/skills/rico-research/SKILL.md`: project skill location for GitHub Copilot in VS Code.
- `AGENTS.md`: shared repository guidance for Codex-style agents.
- `GEMINI.md`: project context for Gemini CLI.

The two skill files intentionally contain the same workflow so the skill is discoverable in either supported location. Keep them synchronized when editing.

## Enable in VS Code

1. Pull the latest repository changes:
   ```powershell
   git pull origin main
   code .
   ```
2. Open the repository root (the folder containing `AGENTS.md`) in VS Code.
3. For GitHub Copilot, use the Copilot agent/chat experience and select the `rico-research` skill from the available skills/customizations list, or ask it to use that skill.
4. For OpenAI Codex, use the Codex agent integration and select `rico-research`; project skills are discovered from `.agents/skills/`.
5. For Gemini CLI, run it from the repository root so it can load `GEMINI.md`. Ask it to follow the Rico AI research workflow. If the skill is not listed in Gemini's skill picker, the root context file still supplies the core project rules.

## Example prompts

- `Use rico-research to compare these architectures and cite primary documentation.`
- `Use Rico AI to review this module for correctness, security, and maintainability.`
- `Research this bug from the official docs, inspect the code, then propose a tested fix.`

## Important limitation

This adds Rico AI's reusable instructions/workflow to the repository. It does **not** connect VS Code to ChatGPT's private plugin runtime, create a remote MCP server, grant GitHub permissions, or provide a hosted knowledge database. Those require separately implemented and authenticated services. The skill can only use tools exposed by the selected VS Code agent.
