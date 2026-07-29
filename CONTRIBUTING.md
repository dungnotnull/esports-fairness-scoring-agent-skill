# Contributing to esports-fairness-scoring

Thank you for your interest in contributing to esports-fairness-scoring! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Project Structure](#project-structure)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Submit Changes](#submit-changes)
- [Reporting Issues](#reporting-issues)

## Code of Conduct

Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## How to Contribute

We welcome contributions in the following areas:

- **Bug fixes**: Fixing reported issues
- **New features**: Adding new functionality
- **Documentation**: Improving docs and examples
- **Tests**: Enhancing test coverage
- **Knowledge base**: Updating SECOND-KNOWLEDGE-BRAIN.md with domain research

## Development Setup

### Prerequisites

- Python 3.11 or higher
- Git
- Virtual environment (recommended)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/972026/258-esports-fairness-scoring.git
   cd 258-esports-fairness-scoring
   ```

2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -e .
   ```

4. Install pre-commit hooks (optional):
   ```bash
   pre-commit install
   ```

### Running Tests

```bash
# Run all validators
make test

# Run individual test suites
python tools/validate_project.py
python tools/test_knowledge_updater.py
python tools/run_test_scenarios.py
```

### Building Knowledge Base

```bash
# Dry-run to see what would be added
python tools/knowledge_updater.py --dry-run

# Update knowledge base
python tools/knowledge_updater.py

# News-only update
python tools/knowledge_updater.py --news-only
```

## Project Structure

```
esports-fairness-scoring/
├── skills/                  # Skill definition files
│   ├── main.md             # Main harness orchestrator
│   └── sub-*.md            # Sub-skill implementations
├── tools/                   # Python utilities
│   ├── knowledge_updater.py # Knowledge crawl pipeline
│   ├── validate_project.py  # 8-File Contract validator
│   ├── test_knowledge_updater.py
│   └── run_test_scenarios.py
├── tests/                   # Test definitions and results
│   ├── test-scenarios.md
│   └── TEST_RESULTS.md
├── SECOND-KNOWLEDGE-BRAIN.md # Living knowledge base
├── CLAUDE.md               # Skill identity and configuration
├── PROJECT-detail.md       # Technical specification
├── PROJECT-DEVELOPMENT-PHASE-TRACKING.md
├── README.md               # Public documentation
├── CHANGELOG.md            # Version history
├── CONTRIBUTING.md          # This file
├── requirements.txt        # Python dependencies
└── LICENSE                 # MIT License
```

## Coding Standards

### Python Code

- Follow PEP 8 style guide
- Use type hints for function signatures
- Write docstrings for all public functions
- Maximum line length: 100 characters
- Use meaningful variable and function names

### Markdown Files

- Use consistent heading hierarchy
- Add frontmatter to skill files (name, description)
- Include YAML frontmatter with `---` delimiters
- Use LF line endings (not CRLF)

### Skill Files

Each skill file must include:
- YAML frontmatter (name, description)
- Role & Persona section
- Workflow section
- Tools section
- Output Format section
- Quality Gates section

## Testing Guidelines

### Validation Requirements

All changes must pass:

1. **8-File Contract validation**: `python tools/validate_project.py`
2. **Unit tests**: `python tools/test_knowledge_updater.py`
3. **Integration tests**: `python tools/run_test_scenarios.py`

### Test Coverage

- New features must include test scenarios
- Knowledge base updates must be validated
- Quality gates must be exercised

### Documentation Tests

- All code examples must be valid
- Installation instructions must be tested
- Usage examples must work as documented

## Submit Changes

### Pull Request Process

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Make your changes and commit
4. Run tests: `make test`
5. Push to your fork: `git push origin feature/my-feature`
6. Open a pull request

### Pull Request Checklist

- [ ] Tests pass locally
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Commit messages follow conventional commits
- [ ] Code follows style guidelines
- [ ] No merge conflicts

### Commit Message Format

Use conventional commit format:

```
type(scope): description

[optional body]

[optional footer]
```

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`

Example:
```
feat(knowledge): add Semantic Scholar API integration

Implements paper search and retrieval from Semantic Scholar
with SHA256 deduplication and relevance scoring.

Closes #123
```

## Reporting Issues

### Bug Reports

Include:
- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Error messages or logs

### Feature Requests

Include:
- Use case description
- Proposed implementation
- Alternative approaches considered
- Impact on existing functionality

### Knowledge Base Updates

To suggest additions to SECOND-KNOWLEDGE-BRAIN.md:
- Include full citation (author, year, title, venue, DOI)
- Provide relevance to domain
- Suggest evidence tier (1-4)

## Additional Resources

- [Project Documentation](README.md)
- [Technical Specification](PROJECT-detail.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security Policy](SECURITY.md)
- [972026 Skill Library Standard](https://github.com/972026/skill-library)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
