# us-oriv-doc-agent

This repository is internal tool for documentation writing
---

## 🚧 Working Branches & Contribution Rules

To ensure smooth collaboration, follow these branching and merging policies:

- The main working branch is **`dev`**.
- All contributors must **create branches off `dev`** (e.g., `feature/...`, `fix/...`).
- **Do not commit directly to `dev`**. Always create a **pull request** from your branch to `dev`.
- The **`QA`** branch is used for staging/testing. **Only admins** can create pull requests to `QA`.
- The `main` branch is reserved for production deployment (not actively used during development).

---

## 🌿 Branch Naming Conventions

Use the following conventions for naming your branches:

| Branch Prefix | Purpose                          | Example Branch Name           |
| ------------- | -------------------------------- | ----------------------------- |
| `feature/`    | New features                     | `feature/user-authentication` |
| `fix/`        | Bug fixes                        | `fix/login-error`             |
| `chore/`      | Maintenance or non-feature tasks | `chore/update-dependencies`   |
| `docs/`       | Documentation updates            | `docs/api-reference`          |
| `refactor/`   | Code refactoring                 | `refactor/cleanup-services`   |
| `perf/`       | Performance improvements         | `perf/query-optimization`     |
| `test/`       | Adding or updating tests         | `test/add-user-model-tests`   |
| `experiment/` | Experimental work                | `experiment/ai-prototype`     |
| `deploy/`     | Deployment-related changes       | `deploy/k8s-config-update`    |
| `style/`      | Styling or UI changes            | `style/header-css-update`     |
| `wip/`        | Work in progress (temporary)     | `wip/new-dashboard-layout`    |

---

## 📝 Commit Message Prefixes & Gitmoji

Use these prefixes and Gitmojis in your commit messages:

| Prefix        | Gitmoji                          | Description                        |
| ------------- | -------------------------------- | ---------------------------------- |
| `build:`      | 📦 `:package:`                   | Update compiled files or packages. |
| `chore:`      | 🔧 `:wrench:`                    | Miscellaneous tasks.               |
| `deploy:`     | 🚀 `:rocket:`                    | Deployment updates.                |
| `docs:`       | 📚 `:books:`                     | Documentation updates.             |
| `experiment:` | ⚗️ `:alembic:`                   | Experimental changes.              |
| `feat:`       | ✨ `:sparkles:`                  | New features.                      |
| `enhance:`    | 🌟 `:star:`                      | Feature enhancements.              |
| `fix:`        | 🐛 `:bug:`                       | Bug fixes.                         |
| `move:`       | 🚚 `:truck:`                     | Moving or renaming files.          |
| `perf:`       | ⚡ `:zap:`                       | Performance improvements.          |
| `refactor:`   | ♻️ `:recycle:`                   | Code refactoring.                  |
| `remove:`     | 🔥 `:fire:`                      | Removing code or files.            |
| `security:`   | 🔒 `:lock:`                      | Security fixes.                    |
| `style:`      | 💄 `:lipstick:`                  | UI/styling changes.                |
| `test:`       | 🧪 `:test_tube:`                 | Adding or updating tests.          |
| `wip:`        | 🚧 `:construction:`              | Work in progress.                  |
| `merge:`      | 🔀 `:twisted_rightwards_arrows:` | Merging branches.                  |

---

## 🚀 Installation

Ensure you have **Python >= 3.10 and < 3.13** installed. This project uses [`uv`](https://docs.astral.sh/uv/) for fast dependency management.

### 1. Install `uv` (if not already installed)

```bash
pip install uv
```

### 2. Sync project dependencies

```bash
uv sync
```

## 📦 Adding New Packages

To add new packages via `uv`:

```bash
uv add <package-name>
```

Examples:

```bash
uv add requests
uv add --dev black
```

You can also specify versions:

```bash
uv add requests==2.31.0
```
