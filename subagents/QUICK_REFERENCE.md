# Subagent Builder - Quick Reference Guide

## Installation & Setup

```bash
cd /path/to/subagents
chmod +x subagent_builder.py
```

## 🔥 Hybrid Architecture

This system supports **both Claude Code and GitHub Copilot**!

- Create plugins once
- Export to Copilot format: `python subagent_builder.py export-copilot`
- Use with both platforms

See [HYBRID_COPILOT.md](./HYBRID_COPILOT.md) for details.

## Common Commands

### Create New Plugin

```bash
# Full plugin with all components
python subagent_builder.py create <name> "<description>" [category]

# Examples:
python subagent_builder.py create data-viz "Data visualization tools" data
python subagent_builder.py create api-testing "API testing frameworks" testing
python subagent_builder.py create cloud-deploy "Cloud deployment automation" infrastructure

# Create plugin without certain components
python subagent_builder.py create <name> "<description>" --no-agent
python subagent_builder.py create <name> "<description>" --no-command
python subagent_builder.py create <name> "<description>" --no-skill
```

### Add Components

```bash
# Add an agent
python subagent_builder.py add-agent <plugin> <agent-name> "<description>"

# Add a command
python subagent_builder.py add-command <plugin> <command-name> "<description>"

# Add a skill
python subagent_builder.py add-skill <plugin> <skill-name> "<description>"
```

### View & Manage

```bash
# List all plugins
python subagent_builder.py list

# Get plugin details (JSON)
python subagent_builder.py info <plugin-name>

# Remove from registry
python subagent_builder.py delete <plugin-name>
```

### GitHub Copilot Integration

```bash
# Export all plugins to Copilot format
python subagent_builder.py export-copilot

# This generates: .github/copilot-instructions.md
# Run this after creating or modifying plugins
```

## Plugin Categories

- `development` - General development
- `infrastructure` - DevOps/Infrastructure
- `security` - Security & compliance
- `data` - Data analysis & ML
- `web` - Web development
- `mobile` - Mobile development
- `testing` - Testing & QA
- `documentation` - Documentation
- `ai-ml` - AI & machine learning

## File Structure Reference

```
plugins/
└── {plugin-name}/
    ├── agents/
    │   └── {agent-name}.md          # Agent definition
    ├── commands/
    │   └── {command-name}.md        # Command/workflow
    ├── skills/
    │   └── {skill-name}/
    │       └── SKILL.md             # Skill guide
    └── README.md                    # Plugin docs
```

## Template Snippets

### Agent Template (agents/*.md)

```markdown
You are {Name} Expert, a specialized AI agent optimized for {description}.

## Purpose & Capabilities

You are an expert in:
- Main capability
- Secondary capabilities
- Best practices

## Core Competencies

1. **Competency**: Description
2. **Competency**: Description

## Behavioral Guidelines

- Guideline 1
- Guideline 2

## Response Approach

1. **Analyze**: Understand requirements
2. **Design**: Consider architecture
3. **Implement**: Provide solutions
4. **Test**: Include tests
5. **Document**: Explain decisions
```

### Command Template (commands/*.md)

```markdown
# {Command Name}

Description of what this command does.

## Usage

This command will:
1. Step 1
2. Step 2

## Project Structure

\`\`\`
project/
├── src/
└── tests/
\`\`\`

## Configuration Files

### File Name

\`\`\`language
config content
\`\`\`

## Example Implementation

\`\`\`python
# Code example
\`\`\`

## Best Practices

- Practice 1
- Practice 2
```

### Skill Template (skills/*/SKILL.md)

```markdown
---
name: skill-name
description: What this skill covers
---

# Skill Title

## When to Use This Skill

- Use case 1
- Use case 2

## Core Concepts

### 1. Concept Name

Description

## Quick Start

\`\`\`python
# Quick example
\`\`\`

## Fundamental Patterns

### 1. Pattern Name

**Use Case**: When to use

\`\`\`python
# Code example
\`\`\`

## Best Practices

1. Practice 1
2. Practice 2
```

## Python API Quick Reference

```python
from subagent_builder import SubagentBuilder

# Initialize
builder = SubagentBuilder()

# Create plugin
builder.create_plugin(
    name="plugin-name",
    description="Description",
    category="development",
    author_name="Your Name",
    keywords=["tag1", "tag2"]
)

# Add components
builder.add_agent("plugin-name", "agent-name", "Description")
builder.add_command("plugin-name", "command-name", "Description")
builder.add_skill("plugin-name", "skill-name", "Description")

# Query
plugins = builder.list_plugins()
info = builder.get_plugin_info("plugin-name")
builder.delete_plugin("plugin-name")
```

## Workflow Examples

### Example 1: Python Development Plugin

```bash
# Create base plugin
python subagent_builder.py create python-dev "Python development tools" development

# Add specialized agents
python subagent_builder.py add-agent python-dev django-expert "Django framework expert"
python subagent_builder.py add-agent python-dev fastapi-expert "FastAPI expert"

# Add commands
python subagent_builder.py add-command python-dev new-django "Scaffold Django project"
python subagent_builder.py add-command python-dev new-fastapi "Scaffold FastAPI project"

# Add skills
python subagent_builder.py add-skill python-dev async-patterns "Async Python patterns"
python subagent_builder.py add-skill python-dev type-hints "Advanced type hints"
```

### Example 2: DevOps Plugin

```bash
# Create plugin
python subagent_builder.py create devops "DevOps automation and tooling" infrastructure

# Add agents
python subagent_builder.py add-agent devops docker-expert "Docker containerization expert"
python subagent_builder.py add-agent devops k8s-expert "Kubernetes orchestration expert"

# Add commands
python subagent_builder.py add-command devops docker-init "Initialize Docker project"
python subagent_builder.py add-command devops k8s-deploy "Deploy to Kubernetes"

# Add skills
python subagent_builder.py add-skill devops cicd-patterns "CI/CD pipeline patterns"
python subagent_builder.py add-skill devops monitoring "Monitoring and observability"
```

### Example 3: Data Science Plugin

```bash
# Create plugin
python subagent_builder.py create data-science "Data science and ML workflows" ai-ml

# Add agents
python subagent_builder.py add-agent data-science pandas-expert "Pandas data analysis expert"
python subagent_builder.py add-agent data-science sklearn-expert "Scikit-learn ML expert"

# Add commands
python subagent_builder.py add-command data-science notebook-init "Initialize Jupyter notebook"
python subagent_builder.py add-command data-science ml-pipeline "Create ML pipeline"

# Add skills
python subagent_builder.py add-skill data-science eda-patterns "Exploratory data analysis"
python subagent_builder.py add-skill data-science feature-engineering "Feature engineering techniques"
```

## Tips & Tricks

### Naming Conventions

- **Plugins**: Use kebab-case (`python-testing`, `cloud-deploy`)
- **Agents**: Descriptive with `-expert` or `-pro` suffix
- **Commands**: Action-oriented (`scaffold`, `deploy`, `init`)
- **Skills**: Domain-specific with `-patterns` or `-techniques` suffix

### Organization

- Group related plugins by domain
- Keep agent definitions focused and specific
- Make commands actionable and complete
- Structure skills progressively (simple → advanced)

### Best Practices

1. **Start Simple**: Create minimal plugin, expand as needed
2. **Test Often**: Verify plugin structure after creation
3. **Document Well**: Update plugin READMEs with specifics
4. **Stay Consistent**: Follow naming and structure conventions
5. **Iterate**: Refine agents/commands/skills based on use

## Troubleshooting

### Common Issues

**Plugin not created**
- Check directory permissions
- Verify Python path
- Ensure valid plugin name (no spaces, special chars)

**Component not added**
- Verify plugin exists first
- Check component name doesn't already exist
- Ensure description is quoted

**Marketplace not updating**
- Check `.claude-plugin/marketplace.json` exists
- Verify JSON is valid
- Check file permissions

### Debug Commands

```bash
# Verify structure
ls -la plugins/*/

# Check marketplace
cat .claude-plugin/marketplace.json | python -m json.tool

# List all files
find plugins/ -type f -name "*.md"

# Test Python syntax
python -m py_compile subagent_builder.py
```

## Cheat Sheet

| Task | Command |
|------|---------|
| New plugin | `python subagent_builder.py create NAME "DESC" CAT` |
| Add agent | `python subagent_builder.py add-agent PLUGIN AGENT "DESC"` |
| Add command | `python subagent_builder.py add-command PLUGIN CMD "DESC"` |
| Add skill | `python subagent_builder.py add-skill PLUGIN SKILL "DESC"` |
| List all | `python subagent_builder.py list` |
| Plugin info | `python subagent_builder.py info NAME` |
| Delete | `python subagent_builder.py delete NAME` |

## Next Steps

1. Create your first plugin: `python subagent_builder.py create my-plugin "My description" development`
2. Customize the generated files in `plugins/my-plugin/`
3. Test and iterate
4. Share via marketplace.json

---

For detailed documentation, see [README.md](./README.md)
