import pytest
import subprocess

def test_dependency_resolution_in_poetry_env():
    # Check Poetry environment info
    result = subprocess.run(["poetry", "env", "info"], capture_output=True, text=True)
    assert result.returncode == 0, f"Poetry env info failed: {result.stderr}"
    output = result.stdout
    assert "virtualenv" in output, "Not using Poetry virtual environment"

    # Test nbdev import in Poetry env
    import_result = subprocess.run(
        ["poetry", "run", "python", "-c", "from nbdev import *; print('nbdev imported successfully')"],
        capture_output=True, text=True
    )
    assert import_result.returncode == 0, f"nbdev import failed: {import_result.stderr}"
    assert "nbdev imported successfully" in import_result.stdout

    # Test other deps like jupyter
    jupyter_result = subprocess.run(
        ["poetry", "run", "python", "-c", "import jupyter; print('jupyter imported')"],
        capture_output=True, text=True
    )
    assert jupyter_result.returncode == 0, f"jupyter import failed: {jupyter_result.stderr}"

    # Fail on a setup-dependent check to enforce TDD (e.g., nbdev_export requires settings.ini)
    export_result = subprocess.run(
        ["poetry", "run", "nbdev_export"],
        capture_output=True, text=True
    )
    assert export_result.returncode != 0, "nbdev_export should fail without settings.ini (TDD enforcement)"

# This test partially passes imports but fails on export until full setup