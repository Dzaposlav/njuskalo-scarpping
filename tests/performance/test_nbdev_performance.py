import pytest
import subprocess
import time
from pathlib import Path
import json

def create_small_notebook():
    nbs_dir = Path("nbs")
    mock_nb = nbs_dir / "performance_test.ipynb"
    mock_content = {
        "cells": [
            {
                "cell_type": "code",
                "source": "def quick_test():\n    return 42"
            }
        ],
        "metadata": {"kernelspec": {"name": "njuskalo-poetry"}},
        "nbformat": 4,
        "nbformat_minor": 0
    }
    mock_nb.write_text(json.dumps(mock_content))
    return mock_nb

def test_export_performance():
    mock_nb = create_small_notebook()
    start_time = time.time()
    result = subprocess.run(["poetry", "run", "nbdev_export"], capture_output=True, text=True)
    end_time = time.time()
    duration = end_time - start_time
    assert result.returncode == 0, f"Export failed: {result.stderr}"
    assert duration < 5, f"Export took {duration:.2f}s, expected <5s"
    mock_nb.unlink()
    # Cleanup exported file if exists
    (Path("src/njuskalo_scraping") / "performance_test.py").unlink(missing_ok=True)

def test_test_performance():
    start_time = time.time()
    result = subprocess.run(["poetry", "run", "pytest", "-q"], capture_output=True, text=True)
    end_time = time.time()
    duration = end_time - start_time
    assert duration < 5, f"pytest took {duration:.2f}s, expected <5s for small suite"

# Run with: pytest tests/performance/test_nbdev_performance.py -v