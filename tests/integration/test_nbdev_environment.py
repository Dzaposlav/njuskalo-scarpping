import pytest
import subprocess
import json
from jupyter_client.kernelspec import KernelSpecManager

def test_poetry_show_nbdev():
    result = subprocess.run(["poetry", "show", "nbdev"], capture_output=True, text=True)
    assert result.returncode == 0, f"poetry show nbdev failed: {result.stderr}"
    # Further checks can be added once setup is complete

def test_jupyter_kernel_available():
    ksm = KernelSpecManager()
    kernels = ksm.get_all_specs()
    assert "njuskalo-poetry" in kernels, "Njuskalo (Poetry) kernel not found"
    kernel = kernels["njuskalo-poetry"]
    assert kernel["display_name"] == "Njuskalo (Poetry)", "Kernel display name mismatch"

# Run with: pytest tests/integration/test_nbdev_environment.py -v
# Currently fails on kernel check to enforce TDD