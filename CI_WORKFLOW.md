# CI/CD Workflow Documentation

## 🎯 Overview

This project uses a comprehensive CI/CD pipeline to ensure code quality, security, and maintainability. The pipeline leverages modern Python tooling to catch issues early and maintain high standards.

## 🛠️ Tools Used

### 1. **Ruff** - Lightning-fast Python linter and formatter
- **Purpose**: Code linting and formatting
- **Features**: 
  - 10-100x faster than existing tools
  - Replaces Flake8, isort, pyupgrade, and more
  - Auto-fixes most issues
  - Comprehensive rule set (100+ rules enabled)

### 2. **MyPy** - Static type checker
- **Purpose**: Type checking to catch type-related bugs
- **Features**: Helps catch type errors before runtime

### 3. **Bandit** - Security linter
- **Purpose**: Finds common security issues in Python code
- **Features**: 
  - Identifies security vulnerabilities
  - Checks for hard-coded passwords, SQL injection risks, etc.
  - Generates JSON reports

### 4. **Radon** - Code complexity analyzer
- **Purpose**: Detects code smells and complex code
- **Features**:
  - Cyclomatic complexity analysis
  - Maintainability index calculation
  - Helps identify refactoring candidates

### 5. **Safety** - Dependency vulnerability scanner
- **Purpose**: Checks for known security vulnerabilities in dependencies
- **Features**: Scans against a database of known CVEs

### 6. **Pytest** - Testing framework
- **Purpose**: Run unit and integration tests with coverage
- **Features**: 
  - Coverage reports
  - Async test support
  - HTML coverage reports

## 📋 CI Workflows

### Main CI Pipeline (`.github/workflows/ci.yml`)

Runs on every push and pull request. Includes 4 parallel jobs:

#### Job 1: Code Quality Check
- ✅ Ruff linting (fails on errors)
- ✅ Ruff formatting check (fails if not formatted)
- ✅ MyPy type checking (informational)

#### Job 2: Security & Code Smell Detection
- ✅ Bandit security scan
- ✅ Radon complexity analysis
- ✅ Safety dependency vulnerability check
- 📊 Generates security report artifacts

#### Job 3: Run Tests
- ✅ Pytest with coverage
- 📊 Generates HTML coverage reports
- 📊 Uploads coverage artifacts

#### Job 4: Docker Build Test
- ✅ Validates Dockerfile builds successfully

#### Job 5: Summary
- ✅ Aggregates all job results
- ❌ Fails if critical checks fail

### Auto Lint & Format (`.github/workflows/lint-fix.yml`)

Optional workflow to automatically fix linting issues:
- **Trigger**: Comment `/lint-fix` on a PR or run manually
- **Action**: Runs `ruff check --fix` and `ruff format`
- **Result**: Commits fixes automatically

## 🚀 Local Development

### Initial Setup

```bash
# Install all dependencies including dev tools
uv sync --all-groups

# Install pre-commit hooks (optional but recommended)
make pre-commit-install
```

### Running Checks Locally

```bash
# Run all CI checks locally
make ci

# Individual checks
make lint           # Lint code
make lint-fix       # Lint and auto-fix
make format         # Format code
make format-check   # Check formatting
make type-check     # Type checking
make security       # Security scan
make complexity     # Complexity analysis
make test           # Run tests with coverage

# View all available commands
make help
```

### Pre-commit Hooks

Pre-commit hooks run automatically before each commit:

```bash
# Install hooks
make pre-commit-install

# Run manually on all files
make pre-commit-run
```

Hooks included:
- Trailing whitespace removal
- End-of-file fixing
- YAML/JSON/TOML validation
- Large file detection
- Private key detection
- Ruff linting and formatting
- MyPy type checking
- Bandit security scanning

## 📊 Code Quality Standards

### Complexity Thresholds
- **Cyclomatic Complexity**: Max 10 per function
- **Maintainability Index**: Aim for > 65 (good maintainability)
- **Max Arguments**: 7 per function
- **Max Branches**: 15 per function

### Linting Rules
The project uses a comprehensive set of rules from:
- **E/W**: pycodestyle (PEP 8 compliance)
- **F**: pyflakes (logical errors)
- **I**: isort (import sorting)
- **N**: pep8-naming (naming conventions)
- **UP**: pyupgrade (modern Python syntax)
- **B**: flake8-bugbear (common bugs)
- **C4**: flake8-comprehensions (better comprehensions)
- **And 20+ more rule sets** (see `ruff.toml`)

### Code Style
- **Line length**: 100 characters
- **Quote style**: Double quotes
- **Indent**: 4 spaces
- **Line endings**: Unix (LF)

## 🔒 Security Checks

### Bandit Rules
Scans for:
- Hard-coded passwords and secrets
- SQL injection vulnerabilities
- Shell injection risks
- Insecure cryptographic practices
- Unsafe YAML loading
- And more...

### Dependency Scanning
Safety checks all dependencies against CVE databases to identify:
- Known vulnerabilities
- Outdated packages with security issues
- Recommended version upgrades

## 📈 Test Coverage

Tests should maintain high coverage:
- **Target**: > 80% coverage
- **Reports**: HTML reports generated in `htmlcov/`
- **CI**: Coverage reports uploaded as artifacts

## 🐛 Code Smell Detection

Radon identifies:
- **High complexity functions** (CC > 10)
- **Low maintainability code** (MI < 20)
- **Candidates for refactoring**

These are informational and help guide refactoring efforts.

## 💡 Best Practices

1. **Run checks before committing**: Use `make ci` or install pre-commit hooks
2. **Fix issues immediately**: Don't let them accumulate
3. **Keep complexity low**: Refactor functions with CC > 10
4. **Write tests**: Maintain good coverage
5. **Update dependencies**: Regularly check for security updates
6. **Review complexity reports**: Address high-complexity code

## 🔄 Workflow Integration

### Branch Protection Rules (Recommended)

Set up branch protection for `main` and `develop`:
- ✅ Require status checks to pass before merging
- ✅ Require "Code Quality Check" job to pass
- ✅ Require "Docker Build Test" job to pass
- ✅ Require up-to-date branches before merging

### Pull Request Workflow

1. Create feature branch
2. Make changes
3. Run `make ci` locally
4. Push to GitHub
5. CI runs automatically
6. Review CI results and fix any issues
7. (Optional) Comment `/lint-fix` to auto-fix formatting
8. Merge when all checks pass

## 📁 Configuration Files

- **`.github/workflows/ci.yml`**: Main CI pipeline
- **`.github/workflows/lint-fix.yml`**: Auto-fix workflow
- **`ruff.toml`**: Ruff configuration
- **`pyproject.toml`**: Project config (includes tool settings)
- **`.pre-commit-config.yaml`**: Pre-commit hooks
- **`Makefile`**: Development commands

## 🆘 Troubleshooting

### CI Failing on Linting
```bash
# Fix locally
make lint-fix
make format
git add -A
git commit -m "fix: apply linting fixes"
git push
```

### High Complexity Warnings
- Review the function
- Break it into smaller functions
- Simplify conditional logic

### Type Check Errors
- Add type hints
- Use `# type: ignore` for third-party issues
- Update mypy configuration if needed

### Security Issues
- Review Bandit report
- Fix genuine issues
- Add `# nosec` comment for false positives (with justification)

## 📚 Additional Resources

- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [MyPy Documentation](https://mypy.readthedocs.io/)
- [Bandit Documentation](https://bandit.readthedocs.io/)
- [Radon Documentation](https://radon.readthedocs.io/)
- [Pre-commit Documentation](https://pre-commit.com/)
