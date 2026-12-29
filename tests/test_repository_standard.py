"""Repository-standard sanity tests for compliance-template-release-smoke."""

import json
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_required_docs_exist() -> None:
    for rel in (
        "docs/README.md",
        "docs/repository-standard.md",
        "docs/documentation-index.md",
        "docs/verification.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
        "docs/api/README.md",
    ):
        assert (ROOT / rel).is_file(), rel


def test_manuscript_sections_exist() -> None:
    text = (ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8")
    assert "files:" in text


def test_distribution_metadata_matches_the_repository() -> None:
    def read(path: str) -> str:
        return (ROOT / path).read_text(encoding="utf-8")

    project = tomllib.loads(read("pyproject.toml"))["project"]
    citation = yaml.safe_load(read("CITATION.cff"))
    codemeta = json.loads(read("codemeta.json"))
    publication = yaml.safe_load(read("docs/manuscript/config.yaml"))["publication"]

    repository = "docxology/template-release-smoke"
    url = f"https://github.com/{repository}"
    assert project["name"] == "compliance-template-release-smoke"
    assert project["urls"]["Repository"] == url
    assert citation["repository-code"] == citation["url"] == url
    assert codemeta["codeRepository"] == url
    assert publication["github_repository"] == repository
    assert publication["repository_url"] == url

    assert read("LICENSE").startswith("MIT License\n")
    assert project["license"] == citation["license"] == "MIT"
    assert codemeta["license"] == "https://spdx.org/licenses/MIT"
