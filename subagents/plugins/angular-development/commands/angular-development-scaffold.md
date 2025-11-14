# Angular-Development Scaffolding Command

Scaffold a new modern angular development with standalone components and signals project with modern best practices.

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
description = "Modern Angular development with standalone components and signals"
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
"""Main module for PROJECT_NAME"""


def hello(name: str = "World") -> str:
    """
    Return a greeting message.

    Args:
        name: Name to greet

    Returns:
        Greeting message
    """
    return f"Hello, angular-development!"


def main() -> None:
    """Main entry point"""
    print(hello())


if __name__ == "__main__":
    main()
```

### tests/test_main.py

```python
"""Tests for main module"""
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
