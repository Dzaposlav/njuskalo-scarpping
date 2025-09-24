# Research: nbdev Setup with Poetry Integration

## Research Tasks
- Best practices for installing and configuring nbdev in a Poetry-managed Python project.
- Integration of Jupyter notebooks with Poetry virtual environments.
- Exporting notebook code to src/ layout while maintaining modularity.
- Compatibility with existing testing (pytest) and documentation workflows.

## Consolidated Findings

### Decision 1: Install nbdev via Poetry
**Decision**: Add nbdev as a development dependency in pyproject.toml using `poetry add --group dev nbdev`. This ensures version locking and reproducible environments.

**Rationale**: Poetry is the project's dependency manager (per constitution). Installing nbdev via Poetry avoids conflicts with the virtual environment and aligns with the principle of efficiency and reproducibility. Direct pip installs could bypass Poetry's resolution, leading to inconsistencies.

**Alternatives Considered**:
- Direct pip install in Poetry shell: Possible but bypasses dependency management; rejected for long-term maintenance.
- Conda: Not applicable as project uses Poetry; would introduce another tool.

### Decision 2: Jupyter Environment Activation
**Decision**: Use `poetry shell` or `poetry run jupyter` to launch Jupyter in the Poetry environment. Configure kernel via `python -m ipykernel install --user --name=poetry-env`.

**Rationale**: Ensures notebooks use the correct dependencies (e.g., langextract, Pydantic) without manual env activation. Supports exploratory development for scraping prototypes while adhering to robustness (consistent envs prevent import errors).

**Alternatives Considered**:
- Global Jupyter with manual env selection: Error-prone; rejected for scalability in team development.
- VS Code Jupyter extension: Complementary but requires explicit env selection; Poetry shell is simpler for CLI workflow.

### Decision 3: nbdev Export Configuration
**Decision**: Create settings.ini in project root with `exporters = [nbdev]` and `src_path = src`. Use `nbdev_export` to convert notebooks in nbs/ to src/njuskalo_scraping/.

**Rationale**: Matches existing src/ structure (models, core, utils). Enables notebook-driven development for data extraction prototypes (e.g., LLM grounding tests) that export cleanly to modules, supporting modularity and data quality principles.

**Alternatives Considered**:
- Default lib/ export: Doesn't align with src/ layout; rejected to avoid refactoring.
- Manual code copy: Violates efficiency; nbdev automates cleaning and export.

### Decision 4: Testing and Documentation Integration
**Decision**: Use `nbdev_test` for notebook tests and integrate with pytest via `poetry run pytest`. Generate docs with `nbdev_docs` pointing to existing docs/.

**Rationale**: Leverages nbdev's built-in testing (asserts in notebooks) alongside pytest for unit/integration. Ensures documentation from notebooks supplements existing docs/ (e.g., Architecture diagram), aligning with development workflow in constitution.

**Alternatives Considered**:
- Separate notebook tests: Duplicates effort; rejected for TDD efficiency.
- No nbdev docs: Misses opportunity for interactive examples; integrate for better developer onboarding.

## Resolved Unknowns
- All Technical Context fields filled without clarification needed.
- No ethical/legal issues (development tool only).
- Confirmed compatibility with Python 3.12+, Poetry, and existing stack.

**Status**: Research complete. Ready for Phase 1 design.