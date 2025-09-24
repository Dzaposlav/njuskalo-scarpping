import pytest
from pydantic import BaseModel, Field, validator
from pathlib import Path
from typing import List
import configparser

class DefaultSection(BaseModel):
    branch: str = Field(..., description="Git branch")
    user: str = Field(..., description="User email")
    description: str = Field(..., description="Project description")
    keywords: str = Field(..., description="Project keywords")
    author: str = Field(..., description="Author name")

class BuildSection(BaseModel):
    build_cmd: str = Field(..., description="Build command")

class TestSection(BaseModel):
    test_cmd: str = Field(..., description="Test command")

class DocsSection(BaseModel):
    doc_path: str = Field(..., description="Docs path")
    doc_url_path: str = Field(..., description="Docs URL path")

class ExportSection(BaseModel):
    src_path: str = Field(..., description="Source path")
    nbs_path: str = Field(..., description="Notebooks path")
    exporters: List[str] = Field(..., description="Exporters list")

class SettingsConfig(BaseModel):
    DEFAULT: DefaultSection
    build: BuildSection
    test: TestSection
    docs: DocsSection
    export: ExportSection

    @validator('*', pre=True)
    def parse_section(cls, v):
        if isinstance(v, str):
            config = configparser.ConfigParser()
            config.read_string(v)
            return {section: dict(config.items(section)) for section in config.sections()}
        return v

def test_settings_ini_validation():
    settings_path = Path("settings.ini")
    assert settings_path.exists(), "settings.ini not found"

    config = configparser.ConfigParser()
    config.read(settings_path)

    # Convert to dict for Pydantic
    config_dict = {section: dict(config.items(section)) for section in config.sections()}

    # Validate with Pydantic
    validated = SettingsConfig(**config_dict)
    assert validated.DEFAULT.branch == "main"
    assert "nbdev" in validated.export.exporters
    assert validated.export.src_path == "src"

# Run with: pytest tests/unit/test_settings_validation.py -v