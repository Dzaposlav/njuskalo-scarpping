import pytest
import subprocess
import os
from pathlib import Path

def test_notebook_export_generates_modules():
    # Create a mock notebook in nbs/ for testing
    nbs_dir = Path("nbs")
    mock_nb = nbs_dir / "mock_export.ipynb"
    mock_content = {
        "cells": [
            {
                "cell_type": "code",
                "source": "def test_function():\n    return 'exported'"
            }
        ],
        "metadata": {"kernelspec": {"name": "njuskalo-poetry"}},
        "nbformat": 4,
        "nbformat_minor": 0
    }
    mock_nb.write_text(json.dumps(mock_content))

    # Run nbdev_export
    result = subprocess.run(["poetry", "run", "nbdev_export"], capture_output=True, text=True, cwd=str(nbs_dir.parent))
    assert result.returncode == 0, f"nbdev_export failed: {result.stderr}"

    # Check if module generated in src/
    src_dir = Path("src/njuskalo_scraping")
    assert (src_dir / "mock_export.py").exists(), "Exported module not found in src/"
    with open(src_dir / "mock_export.py") as f:
        content = f.read()
        assert "def test_function():" in content, "Function not exported correctly"

    # Cleanup
    mock_nb.unlink()
    (src_dir / "mock_export.py").unlink(missing_ok=True)

# This test fails on export command until settings.ini and kernel are set up