# Data Model: nbdev Setup with Poetry Integration

## Entities

### nbdev Configuration
- **Description**: Central configuration for nbdev tools, controlling export, testing, and documentation generation.
- **Attributes**:
  - exporters: List of exporters (e.g., ['nbdev'] for Python modules).
  - src_path: Path to source directory (e.g., 'src').
  - nbs_path: Path to notebooks directory (e.g., 'nbs').
  - doc_path: Path to documentation output (e.g., 'docs').
  - test_mod: Module for running tests (e.g., 'tests').
- **Validation Rules**: Paths must be relative to project root; exporters must include 'nbdev' for integration.
- **Relationships**: References Poetry Dependencies for tool versions; outputs to Development Workflow.

### Poetry Dependencies
- **Description**: Manages project and development dependencies, ensuring reproducible environments.
- **Attributes**:
  - dev_dependencies: List of dev tools (e.g., nbdev, jupyter, pytest).
  - main_dependencies: Core project libs (e.g., selenium, langextract, pydantic).
  - virtual_env_path: Path to Poetry's virtual environment.
- **Validation Rules**: nbdev must be in dev_dependencies; versions locked in pyproject.toml and poetry.lock.
- **Relationships**: Provides environment for nbdev Configuration and Development Workflow.

### Development Workflow
- **Description**: Sequence of steps for notebook-based development, export, testing, and documentation.
- **Attributes**:
  - steps: Ordered list (e.g., ['create_notebook', 'export_code', 'run_tests', 'build_docs']).
  - tools: Associated tools (e.g., jupyter for creation, nbdev_export for export).
- **Validation Rules**: Steps must be executable in Poetry environment; tests must pass before build.
- **Relationships**: Uses nbdev Configuration for export/docs; relies on Poetry Dependencies for tools.

## State Transitions
- Initial: Unconfigured project.
- Setup: Add dependencies, create settings.ini → Configured.
- Development: Create/run notebooks → Exported modules.
- Validation: Run tests/docs → Validated workflow.

No runtime data models needed; focus on configuration entities for setup validation.