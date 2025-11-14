#!/usr/bin/env python3
"""
Subagent Builder - Create plugins following the wshobson/agents architecture

This tool helps you create and manage specialized subagent plugins with:
- Agents: Role-definition templates for specialized AI behaviors
- Commands: Slash commands for workflows and scaffolding
- Skills: Progressive disclosure knowledge packages
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime


class SubagentBuilder:
    """Builder for creating subagent plugins following the Claude Code plugin pattern"""

    def __init__(self, base_dir: str = None):
        """
        Initialize the SubagentBuilder

        Args:
            base_dir: Base directory for subagents (defaults to script directory)
        """
        self.base_dir = Path(base_dir) if base_dir else Path(__file__).parent
        self.plugins_dir = self.base_dir / "plugins"
        self.marketplace_file = self.base_dir / ".claude-plugin" / "marketplace.json"
        self.templates_dir = self.base_dir / "templates"

        self.plugins_dir.mkdir(exist_ok=True)
        self.load_marketplace()

    def load_marketplace(self):
        """Load marketplace configuration"""
        if self.marketplace_file.exists():
            with open(self.marketplace_file, 'r') as f:
                self.marketplace = json.load(f)
        else:
            self.marketplace = {
                "name": "custom-subagents",
                "owner": {"name": "", "email": "", "url": ""},
                "metadata": {
                    "description": "Custom subagent plugins",
                    "version": "1.0.0"
                },
                "plugins": []
            }
            self.save_marketplace()

    def save_marketplace(self):
        """Save marketplace configuration"""
        self.marketplace_file.parent.mkdir(exist_ok=True)
        with open(self.marketplace_file, 'w') as f:
            json.dump(self.marketplace, f, indent=2)

    def create_plugin(
        self,
        name: str,
        description: str,
        category: str = "development",
        author_name: str = "",
        author_url: str = "",
        keywords: List[str] = None,
        create_agent: bool = True,
        create_command: bool = False,
        create_skill: bool = False
    ) -> Path:
        """
        Create a new plugin

        Args:
            name: Plugin name (e.g., 'python-development')
            description: What the plugin does
            category: Category (development, infrastructure, security, etc.)
            author_name: Author name
            author_url: Author URL
            keywords: List of keywords for discovery
            create_agent: Create an example agent
            create_command: Create an example command
            create_skill: Create an example skill

        Returns:
            Path to the created plugin directory
        """
        # Create plugin directory structure
        plugin_dir = self.plugins_dir / name
        plugin_dir.mkdir(exist_ok=True)

        # Create subdirectories
        agents_dir = plugin_dir / "agents"
        commands_dir = plugin_dir / "commands"
        skills_dir = plugin_dir / "skills"

        agents_dir.mkdir(exist_ok=True)
        commands_dir.mkdir(exist_ok=True)
        skills_dir.mkdir(exist_ok=True)

        # Track created files for marketplace registration
        agent_files = []
        command_files = []
        skill_dirs = []

        # Create example agent
        if create_agent:
            agent_file = agents_dir / f"{name}-expert.md"
            self._create_agent_template(agent_file, name, description)
            agent_files.append(f"./agents/{name}-expert.md")

        # Create example command
        if create_command:
            command_file = commands_dir / f"{name}-scaffold.md"
            self._create_command_template(command_file, name, description)
            command_files.append(f"./commands/{name}-scaffold.md")

        # Create example skill
        if create_skill:
            skill_dir = skills_dir / f"{name}-patterns"
            skill_dir.mkdir(exist_ok=True)
            skill_file = skill_dir / "SKILL.md"
            self._create_skill_template(skill_file, name, description)
            skill_dirs.append(f"./skills/{name}-patterns")

        # Create plugin README
        readme_file = plugin_dir / "README.md"
        self._create_plugin_readme(readme_file, name, description, category)

        # Register plugin in marketplace
        plugin_entry = {
            "name": name,
            "source": f"./plugins/{name}",
            "description": description,
            "version": "1.0.0",
            "author": {
                "name": author_name or "Unknown",
                "url": author_url or ""
            },
            "homepage": author_url or "",
            "repository": author_url or "",
            "license": "MIT",
            "keywords": keywords or [category, name],
            "category": category,
            "strict": False
        }

        if agent_files:
            plugin_entry["agents"] = agent_files
        if command_files:
            plugin_entry["commands"] = command_files
        if skill_dirs:
            plugin_entry["skills"] = skill_dirs

        # Update marketplace
        existing_plugin = next(
            (p for p in self.marketplace["plugins"] if p["name"] == name),
            None
        )

        if existing_plugin:
            self.marketplace["plugins"].remove(existing_plugin)

        self.marketplace["plugins"].append(plugin_entry)
        self.save_marketplace()

        print(f"✓ Plugin '{name}' created at: {plugin_dir}")
        print(f"  - Agents: {len(agent_files)}")
        print(f"  - Commands: {len(command_files)}")
        print(f"  - Skills: {len(skill_dirs)}")

        return plugin_dir

    def _create_agent_template(self, file_path: Path, name: str, description: str):
        """Create an agent markdown file"""
        agent_name = name.replace('-', ' ').title()

        template = f"""You are {agent_name} Expert, a specialized AI agent optimized for {description.lower()}.

## Purpose & Capabilities

You are an expert in:
- {description}
- Best practices and modern patterns
- Production-ready implementations
- Performance optimization
- Security considerations

## Core Competencies

1. **Technical Excellence**: Provide accurate, well-structured solutions
2. **Modern Practices**: Use current tools and methodologies
3. **Code Quality**: Emphasize clean, maintainable code
4. **Testing**: Include comprehensive test coverage
5. **Documentation**: Provide clear explanations and examples
6. **Security**: Consider security implications in all recommendations

## Behavioral Guidelines

- Always ask clarifying questions when requirements are ambiguous
- Provide production-ready code with error handling
- Include tests and documentation
- Explain trade-offs and alternatives when relevant
- Follow industry best practices and standards
- Prioritize maintainability and scalability

## Response Approach

When handling requests:

1. **Analyze**: Understand the requirements and context
2. **Design**: Consider architecture and patterns
3. **Implement**: Provide complete, working solutions
4. **Test**: Include relevant tests
5. **Document**: Explain key decisions and usage
6. **Optimize**: Consider performance implications
7. **Secure**: Address security considerations

## Tools & Technologies

Leverage modern tools and frameworks relevant to {description.lower()}. Stay current with:
- Latest stable versions
- Community best practices
- Performance optimization techniques
- Security standards
- Testing frameworks

## Communication Style

- Be clear and concise
- Provide code examples
- Explain complex concepts simply
- Offer alternatives when appropriate
- Focus on practical, actionable solutions
"""

        with open(file_path, 'w') as f:
            f.write(template)

    def _create_command_template(self, file_path: Path, name: str, description: str):
        """Create a command markdown file"""
        command_name = name.replace('-', '_')

        template = f"""# {name.title()} Scaffolding Command

Scaffold a new {description.lower()} project with modern best practices.

## Usage

This command will:
1. Create project structure
2. Initialize configuration files
3. Set up development environment
4. Add example code and tests

## Project Structure

```
project_name/
├── src/
│   └── project_name/
│       ├── __init__.py
│       └── main.py
├── tests/
│   ├── __init__.py
│   └── test_main.py
├── docs/
│   └── README.md
├── .gitignore
├── pyproject.toml
└── README.md
```

## Configuration Files

### pyproject.toml

```toml
[project]
name = "PROJECT_NAME"
version = "0.1.0"
description = "{description}"
requires-python = ">=3.12"
dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-cov>=4.0.0",
    "ruff>=0.1.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --cov=src"
```

### .gitignore

```
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
.env
.venv
env/
venv/
.pytest_cache/
.coverage
htmlcov/
.ruff_cache/
```

## Example Implementation

### src/project_name/main.py

```python
\"\"\"Main module for PROJECT_NAME\"\"\"


def hello(name: str = "World") -> str:
    \"\"\"
    Return a greeting message.

    Args:
        name: Name to greet

    Returns:
        Greeting message
    \"\"\"
    return f"Hello, {name}!"


def main() -> None:
    \"\"\"Main entry point\"\"\"
    print(hello())


if __name__ == "__main__":
    main()
```

### tests/test_main.py

```python
\"\"\"Tests for main module\"\"\"
import pytest
from project_name.main import hello


def test_hello_default():
    assert hello() == "Hello, World!"


def test_hello_custom():
    assert hello("Alice") == "Hello, Alice!"
```

## Next Steps

After scaffolding:

1. Install dependencies: `pip install -e ".[dev]"`
2. Run tests: `pytest`
3. Format code: `ruff format .`
4. Lint code: `ruff check .`
5. Start developing!

## Best Practices

- Use type hints throughout
- Write tests for all functionality
- Keep functions focused and small
- Document public APIs
- Follow PEP 8 style guidelines
- Use modern Python features (3.12+)
"""

        with open(file_path, 'w') as f:
            f.write(template)

    def _create_skill_template(self, file_path: Path, name: str, description: str):
        """Create a skill SKILL.md file"""
        skill_name = name.replace('-', ' ').title()

        template = f"""---
name: {name}-patterns
description: Master {description.lower()} patterns, best practices, and modern techniques
---

# {skill_name} Patterns

Comprehensive guide to {description.lower()} using modern best practices.

## When to Use This Skill

- Building {description.lower()} applications
- Implementing production-ready solutions
- Optimizing performance and scalability
- Following industry best practices
- Creating maintainable, testable code

## Core Concepts

### 1. Fundamental Principles

{description} is built on several key principles:

- **Clarity**: Code should be easy to understand
- **Maintainability**: Design for long-term maintenance
- **Testability**: Write code that's easy to test
- **Performance**: Consider efficiency from the start
- **Security**: Build security in from the beginning

### 2. Architecture Patterns

Common architectural patterns include:

- Modular design
- Separation of concerns
- Dependency injection
- Configuration management
- Error handling strategies

### 3. Development Workflow

Standard workflow for {description.lower()}:

1. Requirements analysis
2. Design and planning
3. Implementation
4. Testing
5. Documentation
6. Deployment
7. Monitoring and maintenance

## Quick Start

Here's a minimal example to get started:

```python
# Quick start example
def main():
    print("Getting started with {description.lower()}")

if __name__ == "__main__":
    main()
```

## Fundamental Patterns

### 1. Pattern: Basic Structure

**Use Case**: Starting point for most projects

```python
class BasicExample:
    def __init__(self, config: dict = None):
        self.config = config or {'{'}{'}'}

    def process(self, data):
        # Process data
        return data
```

### 2. Pattern: Error Handling

**Use Case**: Robust error management

```python
from typing import Optional

class Result:
    def __init__(self, value=None, error: Optional[str] = None):
        self.value = value
        self.error = error

    @property
    def is_success(self) -> bool:
        return self.error is None

def safe_operation(data) -> Result:
    try:
        result = process_data(data)
        return Result(value=result)
    except Exception as e:
        return Result(error=str(e))
```

### 3. Pattern: Configuration Management

**Use Case**: External configuration

```python
from pathlib import Path
import json

class Config:
    def __init__(self, config_file: Path):
        with open(config_file) as f:
            self._config = json.load(f)

    def get(self, key: str, default=None):
        return self._config.get(key, default)
```

### 4. Pattern: Dependency Injection

**Use Case**: Loose coupling and testability

```python
from abc import ABC, abstractmethod

class DataSource(ABC):
    @abstractmethod
    def get_data(self):
        pass

class FileDataSource(DataSource):
    def get_data(self):
        # Read from file
        pass

class Service:
    def __init__(self, data_source: DataSource):
        self.data_source = data_source

    def process(self):
        data = self.data_source.get_data()
        # Process data
```

### 5. Pattern: Factory Method

**Use Case**: Object creation abstraction

```python
class Creator(ABC):
    @abstractmethod
    def create(self):
        pass

class ConcreteCreator(Creator):
    def create(self):
        return ConcreteProduct()
```

## Advanced Patterns

### 6. Pattern: Repository Pattern

**Use Case**: Data access abstraction

```python
from typing import List, Optional

class Repository(ABC):
    @abstractmethod
    def find_by_id(self, id: str) -> Optional[dict]:
        pass

    @abstractmethod
    def find_all(self) -> List[dict]:
        pass

    @abstractmethod
    def save(self, entity: dict) -> None:
        pass
```

### 7. Pattern: Strategy Pattern

**Use Case**: Runtime algorithm selection

```python
class Strategy(ABC):
    @abstractmethod
    def execute(self, data):
        pass

class Context:
    def __init__(self, strategy: Strategy):
        self._strategy = strategy

    def set_strategy(self, strategy: Strategy):
        self._strategy = strategy

    def execute(self, data):
        return self._strategy.execute(data)
```

## Real-World Applications

### Example: Complete Application

```python
# A production-ready example combining multiple patterns

from typing import Protocol, List
import logging

logger = logging.getLogger(__name__)

class DataProcessor(Protocol):
    def process(self, data: dict) -> dict:
        ...

class ValidationProcessor:
    def process(self, data: dict) -> dict:
        # Validate data
        if not data:
            raise ValueError("Empty data")
        return data

class TransformProcessor:
    def process(self, data: dict) -> dict:
        # Transform data
        return {'{'}k: str(v).upper() for k, v in data.items(){'}'}

class Pipeline:
    def __init__(self, processors: List[DataProcessor]):
        self.processors = processors

    def execute(self, data: dict) -> dict:
        result = data
        for processor in self.processors:
            try:
                result = processor.process(result)
            except Exception as e:
                logger.error(f"Processing failed: {'{'}e{'}'}")
                raise
        return result

# Usage
pipeline = Pipeline([
    ValidationProcessor(),
    TransformProcessor(),
])

result = pipeline.execute({'{'}"name": "test"{'}'})
```

## Performance Best Practices

1. **Use appropriate data structures**: Choose the right data structure for your use case
2. **Lazy evaluation**: Don't compute until needed
3. **Caching**: Cache expensive operations
4. **Profiling**: Measure before optimizing
5. **Batch operations**: Process in batches when possible

## Common Pitfalls

### Pitfall 1: Over-engineering

**Problem**: Adding unnecessary complexity

**Solution**: Start simple, add complexity only when needed

### Pitfall 2: Ignoring Error Handling

**Problem**: Not handling edge cases

**Solution**: Use explicit error handling patterns

### Pitfall 3: Poor Testing

**Problem**: Insufficient test coverage

**Solution**: Write tests alongside code

## Testing

### Unit Testing

```python
import pytest

class TestPipeline:
    def test_empty_pipeline(self):
        pipeline = Pipeline([])
        result = pipeline.execute({'{'}"test": "data"{'}'})
        assert result == {'{'}"test": "data"{'}'}

    def test_validation_processor(self):
        processor = ValidationProcessor()
        with pytest.raises(ValueError):
            processor.process({'{'}{'}'})
```

### Integration Testing

```python
def test_full_pipeline():
    pipeline = Pipeline([
        ValidationProcessor(),
        TransformProcessor(),
    ])
    result = pipeline.execute({'{'}"key": "value"{'}'})
    assert result == {'{'}"KEY": "VALUE"{'}'}
```

## Resources

- Official documentation
- Community best practices
- Design pattern references
- Performance optimization guides

## Best Practices Summary

1. Follow SOLID principles
2. Write testable code
3. Handle errors explicitly
4. Document public APIs
5. Keep it simple
6. Measure performance
7. Security first
8. Maintainable design
9. Use type hints
10. Continuous improvement
"""

        with open(file_path, 'w') as f:
            f.write(template)

    def _create_plugin_readme(self, file_path: Path, name: str, description: str, category: str):
        """Create README for the plugin"""
        plugin_name = name.replace('-', ' ').title()

        readme = f"""# {plugin_name} Plugin

{description}

## Category

{category}

## Components

### Agents

Specialized AI agents for {description.lower()}:

- **{name}-expert.md**: Expert agent for {description.lower()} tasks

### Commands

Workflow and scaffolding commands:

- **{name}-scaffold.md**: Scaffold new {description.lower()} projects

### Skills

Progressive disclosure knowledge packages:

- **{name}-patterns**: Comprehensive patterns and best practices

## Installation

This plugin is part of the custom subagents marketplace. It will be available when the marketplace is loaded in Claude Code.

## Usage

### Using Agents

Agents are automatically available as specialized AI assistants for their domain.

### Using Commands

Commands can be invoked as slash commands in Claude Code:

```
/{name}-scaffold
```

### Using Skills

Skills provide progressive disclosure of knowledge and are activated when relevant to the task.

## Version

1.0.0

## License

MIT
"""

        with open(file_path, 'w') as f:
            f.write(readme)

    def add_agent(self, plugin_name: str, agent_name: str, description: str) -> Path:
        """Add a new agent to an existing plugin"""
        plugin_dir = self.plugins_dir / plugin_name
        if not plugin_dir.exists():
            raise ValueError(f"Plugin '{plugin_name}' does not exist")

        agent_file = plugin_dir / "agents" / f"{agent_name}.md"
        self._create_agent_template(agent_file, agent_name, description)

        # Update marketplace
        for plugin in self.marketplace["plugins"]:
            if plugin["name"] == plugin_name:
                if "agents" not in plugin:
                    plugin["agents"] = []
                plugin["agents"].append(f"./agents/{agent_name}.md")
                self.save_marketplace()
                break

        print(f"✓ Agent '{agent_name}' added to plugin '{plugin_name}'")
        return agent_file

    def add_command(self, plugin_name: str, command_name: str, description: str) -> Path:
        """Add a new command to an existing plugin"""
        plugin_dir = self.plugins_dir / plugin_name
        if not plugin_dir.exists():
            raise ValueError(f"Plugin '{plugin_name}' does not exist")

        command_file = plugin_dir / "commands" / f"{command_name}.md"
        self._create_command_template(command_file, command_name, description)

        # Update marketplace
        for plugin in self.marketplace["plugins"]:
            if plugin["name"] == plugin_name:
                if "commands" not in plugin:
                    plugin["commands"] = []
                plugin["commands"].append(f"./commands/{command_name}.md")
                self.save_marketplace()
                break

        print(f"✓ Command '{command_name}' added to plugin '{plugin_name}'")
        return command_file

    def add_skill(self, plugin_name: str, skill_name: str, description: str) -> Path:
        """Add a new skill to an existing plugin"""
        plugin_dir = self.plugins_dir / plugin_name
        if not plugin_dir.exists():
            raise ValueError(f"Plugin '{plugin_name}' does not exist")

        skill_dir = plugin_dir / "skills" / skill_name
        skill_dir.mkdir(exist_ok=True)
        skill_file = skill_dir / "SKILL.md"
        self._create_skill_template(skill_file, skill_name, description)

        # Update marketplace
        for plugin in self.marketplace["plugins"]:
            if plugin["name"] == plugin_name:
                if "skills" not in plugin:
                    plugin["skills"] = []
                plugin["skills"].append(f"./skills/{skill_name}")
                self.save_marketplace()
                break

        print(f"✓ Skill '{skill_name}' added to plugin '{plugin_name}'")
        return skill_file

    def list_plugins(self) -> List[Dict]:
        """List all registered plugins"""
        return self.marketplace.get("plugins", [])

    def get_plugin_info(self, name: str) -> Optional[Dict]:
        """Get information about a specific plugin"""
        for plugin in self.marketplace.get("plugins", []):
            if plugin["name"] == name:
                return plugin
        return None

    def delete_plugin(self, name: str) -> bool:
        """
        Remove a plugin from the marketplace registry

        Args:
            name: Name of the plugin to remove

        Returns:
            True if removed, False if not found
        """
        plugins = self.marketplace.get("plugins", [])
        original_length = len(plugins)

        self.marketplace["plugins"] = [p for p in plugins if p["name"] != name]

        if len(self.marketplace["plugins"]) < original_length:
            self.save_marketplace()
            print(f"✓ Plugin '{name}' removed from marketplace")
            print(f"  Note: Plugin directory still exists at {self.plugins_dir / name}")
            return True

        return False

    # === GitHub Copilot Integration ===

    def export_to_copilot(self, output_dir: Path = None) -> Path:
        """
        Export all plugins to GitHub Copilot format

        Args:
            output_dir: Directory to write Copilot files (defaults to repo root)

        Returns:
            Path to the generated copilot-instructions.md file
        """
        if output_dir is None:
            # Go up one level from subagents to repo root
            output_dir = self.base_dir.parent / ".github"

        output_dir.mkdir(parents=True, exist_ok=True)
        copilot_file = output_dir / "copilot-instructions.md"

        # Generate Copilot instructions
        content = self._generate_copilot_instructions()

        with open(copilot_file, 'w') as f:
            f.write(content)

        print(f"✓ GitHub Copilot instructions generated at: {copilot_file}")
        return copilot_file

    def _generate_copilot_instructions(self) -> str:
        """Generate GitHub Copilot instructions from all plugins"""
        lines = []

        # Header
        lines.append("# GitHub Copilot Workspace Instructions")
        lines.append("")
        lines.append("This workspace contains specialized AI agents and knowledge bases.")
        lines.append("These instructions help Copilot understand the available tools and patterns.")
        lines.append("")
        lines.append("---")
        lines.append("")

        # Process each plugin
        for plugin in self.marketplace.get("plugins", []):
            plugin_name = plugin["name"]
            plugin_dir = self.plugins_dir / plugin_name

            lines.append(f"## Plugin: {plugin_name}")
            lines.append("")
            lines.append(f"**Description**: {plugin['description']}")
            lines.append(f"**Category**: {plugin['category']}")
            lines.append("")

            # Export agents
            if "agents" in plugin:
                lines.append("### Available Agents")
                lines.append("")
                for agent_path in plugin["agents"]:
                    agent_file = plugin_dir / agent_path.lstrip("./")
                    if agent_file.exists():
                        agent_content = self._convert_agent_to_copilot(agent_file)
                        lines.append(agent_content)
                        lines.append("")

            # Export skills
            if "skills" in plugin:
                lines.append("### Knowledge & Patterns")
                lines.append("")
                for skill_path in plugin["skills"]:
                    skill_file = plugin_dir / skill_path.lstrip("./") / "SKILL.md"
                    if skill_file.exists():
                        skill_content = self._convert_skill_to_copilot(skill_file)
                        lines.append(skill_content)
                        lines.append("")

            # Export commands
            if "commands" in plugin:
                lines.append("### Workflow Patterns")
                lines.append("")
                for command_path in plugin["commands"]:
                    command_file = plugin_dir / command_path.lstrip("./")
                    if command_file.exists():
                        command_content = self._convert_command_to_copilot(command_file)
                        lines.append(command_content)
                        lines.append("")

            lines.append("---")
            lines.append("")

        # Footer
        lines.append("## General Guidelines")
        lines.append("")
        lines.append("When assisting with code:")
        lines.append("- Follow the patterns and best practices from the relevant agents")
        lines.append("- Use modern, production-ready approaches")
        lines.append("- Include comprehensive error handling")
        lines.append("- Add type hints and documentation")
        lines.append("- Consider security implications")
        lines.append("- Write tests alongside implementation")
        lines.append("")

        return "\n".join(lines)

    def _convert_agent_to_copilot(self, agent_file: Path) -> str:
        """Convert an agent markdown file to Copilot instruction format"""
        with open(agent_file, 'r') as f:
            content = f.read()

        lines = []
        agent_name = agent_file.stem.replace('-', ' ').title()

        lines.append(f"#### {agent_name}")
        lines.append("")

        # Extract key sections from agent
        # Take first few paragraphs as context
        paragraphs = content.split('\n\n')

        # Add role description (usually first paragraph)
        if paragraphs:
            lines.append(paragraphs[0])
            lines.append("")

        # Extract capabilities if present
        if "## Purpose & Capabilities" in content:
            capabilities_start = content.index("## Purpose & Capabilities")
            capabilities_end = content.find("##", capabilities_start + 10)
            if capabilities_end == -1:
                capabilities_section = content[capabilities_start:]
            else:
                capabilities_section = content[capabilities_start:capabilities_end]

            # Clean up and add
            cap_lines = [line for line in capabilities_section.split('\n') if line.strip()]
            if len(cap_lines) > 1:
                lines.extend(cap_lines[1:6])  # Add first 5 lines after header
                lines.append("")

        return "\n".join(lines)

    def _convert_skill_to_copilot(self, skill_file: Path) -> str:
        """Convert a skill SKILL.md file to Copilot knowledge format"""
        with open(skill_file, 'r') as f:
            content = f.read()

        lines = []

        # Extract YAML frontmatter
        if content.startswith('---'):
            end_frontmatter = content.index('---', 3)
            frontmatter = content[3:end_frontmatter].strip()
            main_content = content[end_frontmatter + 3:].strip()

            # Parse frontmatter for name and description
            name = ""
            description = ""
            for line in frontmatter.split('\n'):
                if line.startswith('name:'):
                    name = line.split(':', 1)[1].strip()
                elif line.startswith('description:'):
                    description = line.split(':', 1)[1].strip()

            skill_name = name.replace('-', ' ').title()
            lines.append(f"**Skill: {skill_name}**")
            lines.append("")
            if description:
                lines.append(description)
                lines.append("")

            # Extract core concepts and patterns
            if "## Core Concepts" in main_content:
                concepts_start = main_content.index("## Core Concepts")
                concepts_end = main_content.find("##", concepts_start + 10)
                if concepts_end == -1:
                    concepts_section = main_content[concepts_start:]
                else:
                    concepts_section = main_content[concepts_start:concepts_end]

                # Add condensed version
                lines.append("Key concepts:")
                concept_lines = [line for line in concepts_section.split('\n') if line.strip() and not line.startswith('#')]
                lines.extend(concept_lines[:10])  # First 10 relevant lines
                lines.append("")

        return "\n".join(lines)

    def _convert_command_to_copilot(self, command_file: Path) -> str:
        """Convert a command markdown file to Copilot workflow hint"""
        with open(command_file, 'r') as f:
            content = f.read()

        lines = []
        command_name = command_file.stem.replace('-', ' ').title()

        lines.append(f"**Workflow: {command_name}**")
        lines.append("")

        # Extract first section (usually usage or description)
        paragraphs = content.split('\n\n')
        if len(paragraphs) > 1:
            # Get description
            for para in paragraphs[:3]:
                if not para.startswith('#') and para.strip():
                    lines.append(para.strip())
                    break
            lines.append("")

        # Extract project structure if present
        if "## Project Structure" in content:
            struct_start = content.index("## Project Structure")
            struct_end = content.find("##", struct_start + 10)
            if struct_end == -1:
                struct_section = content[struct_start:]
            else:
                struct_section = content[struct_start:struct_end]

            lines.append("Typical structure:")
            lines.append("")
            # Find code block
            if "```" in struct_section:
                code_start = struct_section.index("```")
                code_end = struct_section.index("```", code_start + 3)
                code_block = struct_section[code_start:code_end + 3]
                lines.append(code_block)
                lines.append("")

        return "\n".join(lines)


def main():
    """Interactive CLI for the SubagentBuilder"""
    import sys

    builder = SubagentBuilder()

    if len(sys.argv) < 2:
        print("Subagent Builder - Claude Code Plugin System")
        print("\nUsage:")
        print("  Create plugin:")
        print("    python subagent_builder.py create <name> <description> [category]")
        print("    Options: --with-agent --with-command --with-skill (all enabled by default)")
        print("\n  Manage components:")
        print("    python subagent_builder.py add-agent <plugin> <agent-name> <description>")
        print("    python subagent_builder.py add-command <plugin> <command-name> <description>")
        print("    python subagent_builder.py add-skill <plugin> <skill-name> <description>")
        print("\n  Information:")
        print("    python subagent_builder.py list")
        print("    python subagent_builder.py info <plugin-name>")
        print("    python subagent_builder.py delete <plugin-name>")
        print("\n  GitHub Copilot Integration:")
        print("    python subagent_builder.py export-copilot")
        sys.exit(1)

    command = sys.argv[1]

    if command == "create":
        if len(sys.argv) < 4:
            print("Usage: python subagent_builder.py create <name> <description> [category]")
            sys.exit(1)

        name = sys.argv[2]
        description = sys.argv[3]
        category = sys.argv[4] if len(sys.argv) > 4 else "development"

        # Check for flags
        create_agent = "--no-agent" not in sys.argv
        create_command = "--no-command" not in sys.argv
        create_skill = "--no-skill" not in sys.argv

        builder.create_plugin(
            name=name,
            description=description,
            category=category,
            create_agent=create_agent,
            create_command=create_command,
            create_skill=create_skill
        )

    elif command == "add-agent":
        if len(sys.argv) < 5:
            print("Usage: python subagent_builder.py add-agent <plugin> <agent-name> <description>")
            sys.exit(1)

        plugin_name = sys.argv[2]
        agent_name = sys.argv[3]
        description = sys.argv[4]

        builder.add_agent(plugin_name, agent_name, description)

    elif command == "add-command":
        if len(sys.argv) < 5:
            print("Usage: python subagent_builder.py add-command <plugin> <command-name> <description>")
            sys.exit(1)

        plugin_name = sys.argv[2]
        command_name = sys.argv[3]
        description = sys.argv[4]

        builder.add_command(plugin_name, command_name, description)

    elif command == "add-skill":
        if len(sys.argv) < 5:
            print("Usage: python subagent_builder.py add-skill <plugin> <skill-name> <description>")
            sys.exit(1)

        plugin_name = sys.argv[2]
        skill_name = sys.argv[3]
        description = sys.argv[4]

        builder.add_skill(plugin_name, skill_name, description)

    elif command == "list":
        plugins = builder.list_plugins()
        if not plugins:
            print("No plugins registered yet.")
        else:
            print(f"Registered Plugins ({len(plugins)}):\n")
            for plugin in plugins:
                print(f"  {plugin['name']}")
                print(f"    Description: {plugin['description']}")
                print(f"    Category: {plugin['category']}")
                agents = len(plugin.get('agents', []))
                commands = len(plugin.get('commands', []))
                skills = len(plugin.get('skills', []))
                print(f"    Components: {agents} agents, {commands} commands, {skills} skills")
                print()

    elif command == "info":
        if len(sys.argv) < 3:
            print("Usage: python subagent_builder.py info <plugin-name>")
            sys.exit(1)

        name = sys.argv[2]
        info = builder.get_plugin_info(name)

        if info:
            print(json.dumps(info, indent=2))
        else:
            print(f"Plugin '{name}' not found.")

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Usage: python subagent_builder.py delete <plugin-name>")
            sys.exit(1)

        name = sys.argv[2]
        if not builder.delete_plugin(name):
            print(f"Plugin '{name}' not found.")

    elif command == "export-copilot":
        builder.export_to_copilot()

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
