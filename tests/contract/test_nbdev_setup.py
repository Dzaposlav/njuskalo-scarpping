import pytest
import yaml
from pathlib import Path

# Load the contract schema
contract_path = Path("features/002-nbdev-setup-with/contracts/nbdev-setup.yaml")
with open(contract_path) as f:
    schema = yaml.safe_load(f)

def test_pyproject_toml_matches_schema():
    # TODO: Implement actual validation against pyproject.toml
    # For now, fail to enforce TDD
    assert False, "pyproject.toml validation not implemented"

def test_settings_ini_matches_schema():
    # TODO: Implement validation for settings.ini (which doesn't exist yet)
    assert False, "settings.ini validation not implemented"

def test_jupyter_kernels_match_schema():
    # TODO: Check available kernels
    assert False, "Jupyter kernels validation not implemented"