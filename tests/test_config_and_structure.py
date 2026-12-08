import os
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_default_config_loads():
    config_path = Path(os.environ.get("CDE_CONFIG", ROOT / "config" / "default.toml"))
    if not config_path.is_absolute():
        config_path = ROOT / config_path
    assert config_path.exists(), f"Missing config file: {config_path}"

    with config_path.open("rb") as f:
        data = tomllib.load(f)

    assert data["project"]["name"] == "cde"
    for key in ("docs_dir", "domains_dir", "dialogues_dir", "pptx_dir"):
        target = ROOT / data["paths"][key]
        assert target.is_dir(), f"Configured path missing: {target}"


def test_documentation_and_assets_exist():
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "docs" / "specification.md").is_file()
    assert (ROOT / "docs" / "assets" / "livive-banner.png").is_file()
    assert (ROOT / "docker" / "Dockerfile").is_file()
    assert (ROOT / ".github" / "workflows" / "ci.yml").is_file()
