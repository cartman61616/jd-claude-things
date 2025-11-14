# Hybrid Architecture: Claude Code + GitHub Copilot

This subagent system supports **both Claude Code and GitHub Copilot** through a hybrid architecture that maintains a single source of truth while generating platform-specific output formats.

## Architecture Overview

```
┌─────────────────────────────────────────┐
│   Single Source of Truth                │
│   plugins/                               │
│   ├── agents/      (markdown)            │
│   ├── commands/    (markdown)            │
│   └── skills/      (markdown)            │
└─────────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
        ▼                       ▼
┌───────────────┐      ┌────────────────────┐
│  Claude Code  │      │  GitHub Copilot    │
│               │      │                    │
│  marketplace  │      │  .github/          │
│  .json        │      │  copilot-          │
│               │      │  instructions.md   │
└───────────────┘      └────────────────────┘
```

## How It Works

### 1. Create Plugins Once
When you create or modify plugins, you're working with the source files:

```bash
python subagent_builder.py create my-plugin "Description" category
```

This creates:
- `plugins/my-plugin/agents/` - Agent definitions
- `plugins/my-plugin/commands/` - Command workflows
- `plugins/my-plugin/skills/` - Knowledge skills
- Updates `marketplace.json` for Claude Code

### 2. Export for Copilot
Convert your plugins to GitHub Copilot format:

```bash
python subagent_builder.py export-copilot
```

This generates:
- `.github/copilot-instructions.md` - Workspace instructions for Copilot

The export automatically:
- Converts agents to Copilot persona descriptions
- Extracts key knowledge from skills
- Transforms commands into workflow patterns
- Optimizes for Copilot's token limits

## Conversion Process

### Agents → Copilot Personas

**Source** (agents/data-expert.md):
```markdown
You are Data Expert, a specialized AI agent optimized for data analysis.

## Purpose & Capabilities

You are an expert in:
- Data analysis and visualization
- Statistical methods
- Machine learning workflows
...
```

**Copilot Output**:
```markdown
#### Data Expert

You are Data Expert, a specialized AI agent optimized for data analysis.

You are an expert in:
- Data analysis and visualization
- Statistical methods
- Machine learning workflows
...
```

### Skills → Knowledge Sections

**Source** (skills/async-patterns/SKILL.md):
```markdown
---
name: async-patterns
description: Master Python asyncio patterns
---

## Core Concepts

### 1. Event Loop
The event loop is...
```

**Copilot Output**:
```markdown
**Skill: Async Patterns**

Master Python asyncio patterns

Key concepts:
- Event loop management
- Async/await syntax
...
```

### Commands → Workflow Patterns

**Source** (commands/scaffold.md):
```markdown
# Project Scaffolding

Create a new project with:
1. Directory structure
2. Configuration files
...

## Project Structure
\`\`\`
project/
├── src/
└── tests/
\`\`\`
```

**Copilot Output**:
```markdown
**Workflow: Project Scaffolding**

Create a new project with modern best practices.

Typical structure:
\`\`\`
project/
├── src/
└── tests/
\`\`\`
```

## Usage Workflows

### Workflow 1: Initial Setup

```bash
# 1. Create your plugins
python subagent_builder.py create python-dev "Python development tools" development
python subagent_builder.py add-agent python-dev fastapi-expert "FastAPI expert"
python subagent_builder.py add-skill python-dev async-patterns "Async patterns"

# 2. Export for Copilot
python subagent_builder.py export-copilot

# 3. Commit both formats
git add .
git commit -m "Add python-dev plugin for Claude Code and Copilot"
```

### Workflow 2: Adding New Agents

```bash
# 1. Add agent to existing plugin
python subagent_builder.py add-agent python-dev django-expert "Django expert"

# 2. Re-export for Copilot
python subagent_builder.py export-copilot

# 3. Commit changes
git add .
git commit -m "Add Django expert agent"
```

### Workflow 3: Continuous Updates

```bash
# Edit plugin source files directly
vim plugins/python-dev/agents/fastapi-expert.md

# Re-export to update Copilot
python subagent_builder.py export-copilot

# Commit
git add .
git commit -m "Update FastAPI expert agent"
```

## Platform Comparison

| Feature | Claude Code | GitHub Copilot |
|---------|-------------|----------------|
| **Format** | marketplace.json + MD | copilot-instructions.md |
| **Agents** | Full role definitions | Condensed personas |
| **Skills** | Progressive disclosure | Key concepts extract |
| **Commands** | Slash commands | Workflow hints |
| **Auto-loading** | Via marketplace | Workspace-wide |
| **Scope** | Plugin-based | Global instructions |

## Best Practices

### 1. Single Source of Truth
- Always edit source files in `plugins/`
- Never manually edit `.github/copilot-instructions.md`
- Re-export after any changes

### 2. Optimize for Both Platforms
When writing agents/skills/commands:
- **Clear structure**: Both platforms parse markdown
- **Concise descriptions**: Copilot has token limits
- **Code examples**: Useful for both
- **Best practices**: Help both understand patterns

### 3. Regular Exports
- Export after creating/modifying plugins
- Include export in CI/CD pipeline
- Commit both formats together

### 4. Testing
**Claude Code**:
- Load marketplace in Claude Code
- Test agents and commands work as expected

**GitHub Copilot**:
- Check `.github/copilot-instructions.md` is loaded
- Test that Copilot suggestions reflect agent knowledge
- Verify workflow patterns appear in completions

## Advanced Features

### Custom Export Paths

```python
from subagent_builder import SubagentBuilder

builder = SubagentBuilder()

# Export to custom location
builder.export_to_copilot(output_dir=Path("/custom/path/.github"))
```

### Programmatic Export

```python
from subagent_builder import SubagentBuilder
from pathlib import Path

builder = SubagentBuilder()

# Create plugin
builder.create_plugin("ml-ops", "ML operations", "ai-ml")

# Auto-export for Copilot
builder.export_to_copilot()

# Both platforms now have the new plugin
```

### CI/CD Integration

```yaml
# .github/workflows/update-copilot.yml
name: Update Copilot Instructions

on:
  push:
    paths:
      - 'subagents/plugins/**'

jobs:
  export:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Export to Copilot
        run: |
          cd subagents
          python subagent_builder.py export-copilot
      - name: Commit changes
        run: |
          git config --local user.email "action@github.com"
          git config --local user.name "GitHub Action"
          git add .github/copilot-instructions.md
          git commit -m "Auto-update Copilot instructions" || true
          git push
```

## Migration Guide

### From Claude Code Only

Already have plugins for Claude Code? Add Copilot support:

```bash
# Navigate to subagents directory
cd subagents

# Export existing plugins to Copilot format
python subagent_builder.py export-copilot

# Commit the new Copilot instructions
git add ../.github/copilot-instructions.md
git commit -m "Add GitHub Copilot support"
```

### From Copilot Only

Have manual Copilot instructions? Migrate to hybrid system:

1. Create equivalent plugins:
```bash
python subagent_builder.py create my-domain "Description" category
```

2. Copy content from existing Copilot instructions to plugin files:
   - Personas → `agents/*.md`
   - Knowledge → `skills/*/SKILL.md`
   - Workflows → `commands/*.md`

3. Export to regenerate:
```bash
python subagent_builder.py export-copilot
```

## Troubleshooting

### Copilot Not Using Instructions

**Check**:
1. File is at `.github/copilot-instructions.md` (repo root)
2. Restart Copilot extension
3. Check file size isn't too large (Copilot has limits)

**Fix**:
```bash
# Verify file location
ls -la .github/copilot-instructions.md

# Check file size
wc -c .github/copilot-instructions.md

# If too large, simplify plugins or split
```

### Instructions Not Updating

**Check**:
1. Did you re-export after changes?
2. Is git tracking the file?

**Fix**:
```bash
# Re-export
cd subagents
python subagent_builder.py export-copilot

# Check git status
git status .github/copilot-instructions.md

# Force add if needed
git add -f .github/copilot-instructions.md
```

### Different Behavior Between Platforms

This is expected! The platforms use instructions differently:

**Claude Code**:
- Explicit agent activation
- Slash commands for workflows
- Progressive skill disclosure

**GitHub Copilot**:
- Passive context awareness
- Background influence on completions
- Always-on workspace context

**Solution**: Optimize content for both use cases in your source plugins.

## Examples

### Example 1: Python Development Plugin

**Source** (`plugins/python-dev/`):
```
python-dev/
├── agents/
│   ├── fastapi-expert.md
│   └── django-expert.md
├── commands/
│   └── python-scaffold.md
└── skills/
    └── async-patterns/
        └── SKILL.md
```

**Claude Code**: Full agents, slash command `/python-scaffold`, progressive async patterns

**Copilot**: Persona context for FastAPI/Django, workflow hints, async pattern knowledge in completions

### Example 2: DevOps Plugin

**Source** (`plugins/devops/`):
```
devops/
├── agents/
│   ├── docker-expert.md
│   └── k8s-expert.md
├── commands/
│   ├── docker-init.md
│   └── k8s-deploy.md
└── skills/
    └── cicd-patterns/
        └── SKILL.md
```

**Claude Code**: Docker/K8s agents, deployment commands, CI/CD skill

**Copilot**: Container/orchestration context, deployment patterns in suggestions

## Maintenance

### Keep Exports in Sync

```bash
# Add to your workflow
cd subagents
python subagent_builder.py export-copilot
git add ../.github/copilot-instructions.md
git commit -m "Update Copilot instructions"
```

### Periodic Review

Monthly review checklist:
- [ ] Are all plugins exported to Copilot?
- [ ] Is `.github/copilot-instructions.md` up to date?
- [ ] Are both platforms providing value?
- [ ] Any platform-specific optimizations needed?

## Resources

- [GitHub Copilot Documentation](https://docs.github.com/en/copilot)
- [Claude Code Documentation](https://docs.claude.com)
- [Copilot Instructions Guide](https://docs.github.com/en/copilot/customizing-copilot/adding-custom-instructions-for-github-copilot)

---

**Summary**: One plugin system, two AI platforms. Write once, export to both, maximize your AI-assisted development!
