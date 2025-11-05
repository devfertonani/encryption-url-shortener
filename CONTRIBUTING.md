# Contributing to Encryption URL Shortener

First off, thank you for considering contributing to this project! It's people like you that make this tool better for everyone.

## Code of Conduct

This project and everyone participating in it is governed by basic principles of respect and professionalism. Please be kind and courteous in all interactions.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected behavior** vs actual behavior
- **Python version** and OS
- **Code samples** if applicable

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title and description** of the feature
- **Use case** explaining why this would be useful
- **Possible implementation** if you have ideas

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/AmazingFeature`)
3. Make your changes
4. Add tests for your changes
5. Ensure all tests pass (`pytest`)
6. Format your code (`black encryption_url_shortener/`)
7. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
8. Push to your branch (`git push origin feature/AmazingFeature`)
9. Open a Pull Request

## Development Setup

1. Clone your fork:
```bash
git clone https://github.com/YOUR_USERNAME/encryption-url-shortener.git
cd encryption-url-shortener
```

2. Install in development mode:
```bash
pip install -e ".[dev]"
```

3. Run tests:
```bash
pytest tests/
```

4. Format code:
```bash
black encryption_url_shortener/
```

5. Check linting:
```bash
flake8 encryption_url_shortener/
```

## Coding Standards

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide
- Use type hints where applicable
- Write docstrings for all functions and classes
- Keep functions focused and simple
- Add tests for new functionality
- Update documentation as needed

## Testing

- Write unit tests for all new features
- Ensure all tests pass before submitting PR
- Aim for high code coverage
- Test edge cases

## Documentation

- Update README.md if adding new features
- Add docstrings to new functions/classes
- Include examples in docstrings
- Update API reference if needed

## Questions?

Feel free to open an issue with the `question` label if you have any questions about contributing!

Thank you for your contributions! 🎉
