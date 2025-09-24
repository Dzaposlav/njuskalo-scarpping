# Nbdev Development Workflow

## Steps for Notebook-Based Development

1. **Create Notebook**: Launch Jupyter with `poetry run jupyter notebook` and create a new notebook in the `nbs/` directory. Use the "Njuskalo (Poetry)" kernel to ensure the correct environment.

2. **Develop and Test in Notebook**: Write code cells for prototyping (e.g., scraping functions, data extraction). Use nbdev features like `show_doc` for documentation and asserts for testing within cells.

3. **Export Code**: Run `poetry run nbdev_export` to convert notebook code to clean Python modules in `src/njuskalo_scraping/`. This maintains modularity by exporting to appropriate submodules (e.g., core, models).

4. **Run Tests**: Execute `poetry run nbdev_test` for notebook tests, followed by `poetry run pytest` for full suite including contract and integration tests.

5. **Build Documentation**: Run `poetry run nbdev_docs` to generate or update documentation in `docs/`, incorporating notebook examples and API docs.

6. **Build Package**: Run `poetry build` to create distributable package artifacts.

## Best Practices
- Commit notebooks and exported modules.
- Use `nbdev_clean` before export to remove outputs.
- Ensure all code is in code cells; markdown for explanations.
- Validate exports with `nbdev_export --chk`.

This workflow supports exploratory development for scraping prototypes while ensuring clean, testable code in src/.