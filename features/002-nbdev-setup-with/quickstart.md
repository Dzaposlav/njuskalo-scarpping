# Quickstart: nbdev Setup with Poetry Integration

## Setup Instructions
1. **Add Dependencies**: Run `poetry add --group dev nbdev jupyter ipykernel pytest` to install nbdev and related tools in the dev group.
2. **Configure nbdev**: Create `settings.ini` in project root:
   ```
   [DEFAULT]
   branch = main
   user = Your Name <your.email@example.com>
   description = Njuskalo Scraping Project
   keywords = scraping nbdev poetry
   author = Your Name
   [build]
   build_cmd = nbdev_export && poetry build
   [test]
   test_cmd = nbdev_test
   [docs]
   doc_path = docs
   doc_url_path = docs
   [export]
   src_path = src
   nbs_path = nbs
   exporters = [nbdev]
   ```
3. **Set Up Jupyter Kernel**: Run `poetry run python -m ipykernel install --user --name=njuskalo-poetry --display-name "Njuskalo (Poetry)"`.
4. **Create Notebooks Directory**: `mkdir nbs` if not exists.
5. **Launch Jupyter**: `poetry run jupyter notebook` and create notebooks in nbs/.
6. **Export and Test**: In notebook, use `from nbdev.showdoc import *`; run `poetry run nbdev_export` to export to src/, then `poetry run nbdev_test` and `poetry run pytest`.

## Test Scenarios (Validation)
These scenarios validate the integration based on acceptance criteria.

### Scenario 1: Environment Configuration
- **Given** Poetry-managed project, **When** nbdev setup initiated (steps 1-3), **Then** `poetry show nbdev` lists nbdev, and Jupyter kernel "Njuskalo (Poetry)" available with project imports (e.g., `import njuskalo_scraping` succeeds).

### Scenario 2: Dependency Resolution
- **Given** nbdev tools used in notebook, **When** code executed (e.g., `from nbdev import *`), **Then** no import errors; all deps resolved via Poetry (check `poetry env info`).

### Scenario 3: Notebook Export
- **Given** Jupyter notebook in nbs/ with code cells, **When** `nbdev_export` run, **Then** Python modules generated in src/njuskalo_scraping/ matching notebook structure, clean (no notebook artifacts).

### Edge Case Validation
- **Dependency Conflict**: **Given** conflicting version added, **When** `poetry install`, **Then** Poetry resolves or errors clearly; manual resolution via `poetry update`.
- **Version Mismatch**: **Given** nbdev/Poetry version incompatibility, **When** export/test run, **Then** error messages guide updates (e.g., `poetry add nbdev@latest`).

Run full validation: `poetry run nbdev_clean --chk` to check exports, `poetry run pytest` for tests.