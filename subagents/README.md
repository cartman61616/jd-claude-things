# Subagent Plugin System

A comprehensive system for creating, managing, and deploying specialized AI subagents following the Claude Code plugin architecture (inspired by [wshobson/agents](https://github.com/wshobson/agents)).

**🔥 Now with GitHub Copilot support!** Write plugins once, use with both Claude Code and GitHub Copilot through our hybrid architecture.

## Overview

This system organizes specialized AI agents, skills, and commands into modular plugins. Each plugin is self-contained and follows a consistent structure:

- **Agents**: Role-definition templates for specialized AI behaviors
- **Commands**: Slash commands for workflows and scaffolding
- **Skills**: Progressive disclosure knowledge packages
- **Hybrid Export**: Automatic conversion to GitHub Copilot format

## Directory Structure

```
subagents/
├── .claude-plugin/
│   └── marketplace.json          # Registry of all plugins
├── plugins/                       # Plugin directory
│   └── {plugin-name}/
│       ├── agents/               # AI agent definitions
│       ├── commands/             # Slash commands
│       ├── skills/               # Knowledge packages
│       └── README.md            # Plugin documentation
├── templates/                     # Templates for new components
├── docs/                         # Documentation
├── subagent_builder.py          # CLI tool for managing plugins
└── README.md                    # This file
```

## Quick Start

### 1. Create a New Plugin

```bash
python subagent_builder.py create <name> "<description>" [category]
```

Example:
```bash
python subagent_builder.py create data-analysis "Advanced data analysis and visualization" development
```

This creates:
- Plugin directory structure
- Example agent (expert.md)
- Example command (scaffold.md)
- Example skill (patterns/SKILL.md)
- Plugin README
- Marketplace registration

### 2. Export for GitHub Copilot

```bash
python subagent_builder.py export-copilot
```

This generates `.github/copilot-instructions.md` with all your plugins converted to Copilot format. Now both Claude Code and GitHub Copilot can use your agents!

**📖 See [HYBRID_COPILOT.md](./HYBRID_COPILOT.md) for complete hybrid architecture documentation.**

### 3. Add Components to Existing Plugin

#### Add an Agent
```bash
python subagent_builder.py add-agent <plugin-name> <agent-name> "<description>"
```

Example:
```bash
python subagent_builder.py add-agent data-analysis pandas-expert "Expert in pandas data manipulation"
```

#### Add a Command
```bash
python subagent_builder.py add-command <plugin-name> <command-name> "<description>"
```

Example:
```bash
python subagent_builder.py add-command data-analysis notebook-setup "Set up Jupyter notebook environment"
```

#### Add a Skill
```bash
python subagent_builder.py add-skill <plugin-name> <skill-name> "<description>"
```

Example:
```bash
python subagent_builder.py add-skill data-analysis statistical-analysis "Statistical analysis techniques"
```

### 3. List All Plugins

```bash
python subagent_builder.py list
```

### 4. Get Plugin Information

```bash
python subagent_builder.py info <plugin-name>
```

### 5. Remove Plugin from Registry

```bash
python subagent_builder.py delete <plugin-name>
```

## Plugin Architecture

### Agents

Agents are markdown files that define specialized AI personas with specific expertise. They include:

- **Purpose & Capabilities**: What the agent specializes in
- **Core Competencies**: Key skills and knowledge areas
- **Behavioral Guidelines**: How the agent should respond
- **Response Approach**: Structured workflow for handling requests
- **Tools & Technologies**: Relevant tools and frameworks

**Location**: `plugins/{plugin-name}/agents/{agent-name}.md`

**Example**:
```markdown
You are Data Analysis Expert, a specialized AI agent optimized for advanced data analysis and visualization.

## Purpose & Capabilities

You are an expert in:
- Data analysis and visualization
- Statistical methods and modeling
- Machine learning workflows
...
```

### Commands

Commands are slash commands that provide workflows, scaffolding, and automation. They include:

- **Usage instructions**: What the command does
- **Project structure**: Directory layout
- **Configuration files**: Setup files and configs
- **Example implementation**: Sample code
- **Best practices**: Guidelines and recommendations

**Location**: `plugins/{plugin-name}/commands/{command-name}.md`

**Usage**: Commands can be invoked as `/{command-name}` in Claude Code (when properly registered)

### Skills

Skills are progressive disclosure knowledge packages that provide comprehensive guides on specific topics. They include:

- **YAML frontmatter**: Metadata (name, description)
- **When to Use**: Scenarios and applications
- **Core Concepts**: Fundamental principles
- **Quick Start**: Minimal example
- **Patterns**: Fundamental and advanced patterns
- **Real-World Applications**: Complete examples
- **Best Practices**: Optimization and testing
- **Common Pitfalls**: Mistakes to avoid

**Location**: `plugins/{plugin-name}/skills/{skill-name}/SKILL.md`

**Structure**:
```markdown
---
name: skill-name
description: Description of what this skill covers
---

# Skill Title

Content goes here...
```

## Marketplace Configuration

The `marketplace.json` file registers all plugins and their components:

```json
{
  "name": "custom-subagents",
  "owner": {
    "name": "Your Name",
    "email": "your.email@example.com",
    "url": "https://github.com/yourusername"
  },
  "metadata": {
    "description": "Custom subagent plugins for specialized AI tasks",
    "version": "1.0.0"
  },
  "plugins": [
    {
      "name": "plugin-name",
      "source": "./plugins/plugin-name",
      "description": "What the plugin does",
      "version": "1.0.0",
      "category": "development",
      "agents": ["./agents/agent.md"],
      "commands": ["./commands/command.md"],
      "skills": ["./skills/skill-name"]
    }
  ]
}
```

## Categories

Plugins can be organized into categories:

- **development**: General development tools
- **infrastructure**: DevOps and infrastructure
- **security**: Security and compliance
- **data**: Data analysis and ML
- **web**: Web development
- **mobile**: Mobile development
- **testing**: Testing and QA
- **documentation**: Documentation tools
- **ai-ml**: AI and machine learning
- **custom**: Custom categories

## CLI Reference

### subagent_builder.py

The main CLI tool for managing the plugin system.

**Commands**:

- `create <name> <description> [category]` - Create a new plugin
  - Options: `--no-agent`, `--no-command`, `--no-skill`

- `add-agent <plugin> <agent-name> <description>` - Add agent to plugin

- `add-command <plugin> <command-name> <description>` - Add command to plugin

- `add-skill <plugin> <skill-name> <description>` - Add skill to plugin

- `list` - List all registered plugins

- `info <plugin-name>` - Show detailed plugin information

- `delete <plugin-name>` - Remove plugin from marketplace registry

## Examples

### Creating a Complete Plugin

```bash
# Create the plugin
python subagent_builder.py create python-testing "Python testing frameworks and patterns" development

# Add specialized agents
python subagent_builder.py add-agent python-testing pytest-expert "Pytest testing expert"
python subagent_builder.py add-agent python-testing unittest-expert "Unittest framework expert"

# Add useful commands
python subagent_builder.py add-command python-testing test-scaffold "Scaffold test structure"
python subagent_builder.py add-command python-testing coverage-report "Generate coverage report"

# Add knowledge skills
python subagent_builder.py add-skill python-testing tdd-patterns "Test-driven development patterns"
python subagent_builder.py add-skill python-testing mocking "Mocking and fixtures"

# List to verify
python subagent_builder.py list
```

### Viewing Plugin Details

```bash
# Get full plugin information
python subagent_builder.py info python-testing

# Output shows:
# - Plugin metadata
# - All agents, commands, and skills
# - File paths
# - Configuration
```

## Best Practices

### Agent Design

1. **Clear Purpose**: Define specific expertise area
2. **Behavioral Guidelines**: Set expectations for responses
3. **Structured Approach**: Provide a workflow for handling requests
4. **Modern Tools**: Reference current tools and frameworks
5. **Security First**: Include security considerations

### Command Design

1. **Complete Examples**: Provide full, working examples
2. **Clear Structure**: Show directory layouts and file organization
3. **Best Practices**: Include recommended patterns
4. **Next Steps**: Guide users on what to do after running command
5. **Configuration**: Include all necessary config files

### Skill Design

1. **Progressive Disclosure**: Start simple, build to advanced
2. **Code Examples**: Provide working code for each pattern
3. **Real-World Focus**: Include practical applications
4. **Testing**: Show how to test implementations
5. **Pitfalls**: Document common mistakes

## Integration with Claude Code

Once created, plugins can be integrated with Claude Code by:

1. **Marketplace Registration**: Plugins are registered in `marketplace.json`
2. **Directory Structure**: Follows Claude Code plugin conventions
3. **Agent Activation**: Agents available as specialized assistants
4. **Command Execution**: Commands invokable via slash commands
5. **Skill Loading**: Skills loaded with progressive disclosure

## Python API

You can also use the SubagentBuilder programmatically:

```python
from subagent_builder import SubagentBuilder

# Initialize builder
builder = SubagentBuilder()

# Create a plugin
builder.create_plugin(
    name="ml-ops",
    description="Machine learning operations and deployment",
    category="ai-ml",
    author_name="Your Name",
    keywords=["ml", "mlops", "deployment"]
)

# Add components
builder.add_agent("ml-ops", "mlflow-expert", "MLflow tracking expert")
builder.add_command("ml-ops", "model-deploy", "Deploy ML model")
builder.add_skill("ml-ops", "model-monitoring", "Model monitoring patterns")

# List plugins
plugins = builder.list_plugins()
for plugin in plugins:
    print(f"{plugin['name']}: {plugin['description']}")

# Get info
info = builder.get_plugin_info("ml-ops")
print(info)
```

## Customization

### Template Modification

Templates can be customized by editing the methods in `subagent_builder.py`:

- `_create_agent_template()`: Customize agent format
- `_create_command_template()`: Customize command structure
- `_create_skill_template()`: Customize skill layout
- `_create_plugin_readme()`: Customize plugin documentation

### Adding Custom Fields

Extend the plugin schema in `create_plugin()` to add custom metadata:

```python
plugin_entry = {
    "name": name,
    "source": f"./plugins/{name}",
    "description": description,
    "version": "1.0.0",
    "custom_field": "custom_value",  # Add custom fields
    # ... rest of fields
}
```

## Troubleshooting

### Plugin Not Showing Up

1. Check `marketplace.json` for correct registration
2. Verify plugin directory exists
3. Ensure all required files are present

### Command Not Working

1. Verify command file exists in `plugins/{name}/commands/`
2. Check marketplace.json has correct command path
3. Ensure markdown format is correct

### Skill Not Loading

1. Check for `SKILL.md` file in skill directory
2. Verify YAML frontmatter is present and valid
3. Ensure skill is registered in marketplace.json

## Version History

- **1.0.0** (2024-11-14): Initial release
  - Core plugin system
  - Agent, command, and skill support
  - CLI tool
  - Marketplace integration

## License

MIT

## Contributing

To contribute new plugins or improvements:

1. Create plugins using the builder tool
2. Test thoroughly
3. Document in plugin README
4. Share via marketplace.json

## Resources

- [Claude Code Documentation](https://docs.claude.com)
- [wshobson/agents](https://github.com/wshobson/agents) - Inspiration for architecture
- [Plugin Best Practices](./docs/) - Additional documentation

## Support

For issues or questions:

1. Check this README
2. Review plugin-specific READMEs
3. Examine example plugins
4. Consult the Python API documentation

---

**Happy building!**
