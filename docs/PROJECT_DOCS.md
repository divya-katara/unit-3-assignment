# Project Documentation

## Overview

This document provides detailed information about the VCS Unit 3 Assignment project structure, workflows, and best practices.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Project Structure](#project-structure)
3. [GitHub Actions Workflows](#github-actions-workflows)
4. [Contributing Guidelines](#contributing-guidelines)
5. [Best Practices](#best-practices)

## Getting Started

### Prerequisites

- Git 2.0 or higher
- Python 3.8+ (for running tests)
- GitHub account
- Basic understanding of version control

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/unit3-assignment.git
cd unit3-assignment
```

2. Install dependencies (if any):
```bash
pip install -r requirements.txt
```

3. Run tests:
```bash
python -m pytest tests/
```

## Project Structure

```
unit3-assignment/
├── .github/
│   └── workflows/
│       ├── hello-actions.yml      # Simple Hello World workflow
│       └── test-workflow.yml      # Testing workflow
├── src/
│   └── calculator.py              # Sample source code
├── tests/
│   └── test_calculator.py         # Unit tests
├── docs/
│   └── PROJECT_DOCS.md            # This file
├── assets/
│   └── images/                    # Screenshots and images
├── README.md                      # Main documentation
├── CONTRIBUTING.md                # Contribution guidelines
├── CODE_OF_CONDUCT.md             # Code of conduct
└── index.html                     # GitHub Pages site
```

## GitHub Actions Workflows

### Hello Actions Workflow

The simplest workflow that prints "Hello GitHub Actions" on every push:

```yaml
name: Hello GitHub Actions
on: [push]
jobs:
  hello:
    runs-on: ubuntu-latest
    steps:
      - name: Print greeting
        run: echo "Hello GitHub Actions"
```

### Test Workflow

More advanced workflow that:
- Installs dependencies
- Runs unit tests
- Reports test results

```yaml
name: Run Tests
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.x'
      - name: Install dependencies
        run: pip install pytest
      - name: Run tests
        run: python -m pytest tests/
```

## Contributing Guidelines

Please read [CONTRIBUTING.md](../CONTRIBUTING.md) for details on:
- Code of conduct
- Pull request process
- Coding standards
- Commit message conventions

## Best Practices

### Commit Messages

Good commit messages:
- ✅ `feat: add calculator module with basic operations`
- ✅ `fix: resolve division by zero error in calculator`
- ✅ `docs: update README with installation instructions`

Bad commit messages:
- ❌ `update`
- ❌ `fix bug`
- ❌ `changes`

### Branch Naming

- Feature branches: `feature/feature-name`
- Bug fixes: `fix/bug-description`
- Documentation: `docs/doc-update`

### Issue Management

- Use descriptive titles
- Add appropriate labels
- Link related issues and PRs
- Assign to milestones
- Update status regularly

## Workflow Interpretation

### Understanding Actions Logs

When viewing GitHub Actions logs:

1. **Green checkmark (✓)**: Step completed successfully
2. **Red X (✗)**: Step failed - click to see error details
3. **Yellow circle**: Step is currently running
4. **Gray dash**: Step was skipped

### Common Issues

**Issue**: Tests failing in Actions but passing locally
**Solution**: Check Python version, dependencies, and environment variables

**Issue**: Workflow not triggering
**Solution**: Verify workflow syntax, branch names, and trigger conditions

## Additional Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Markdown Guide](https://www.markdownguide.org)
- [Git Best Practices](https://git-scm.com/book/en/v2)
- [Semantic Versioning](https://semver.org/)

---

Last updated: November 24, 2025
