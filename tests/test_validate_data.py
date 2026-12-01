"""Data validation: typos and wrong types in data/*.yml must fail CI loudly."""
import pytest
import validate_data as vd

GOOD_SOFTWARE = """
- name: Wavu
  summary: Run isolated pixi Python scripts from Fiji, napari and VS Code.
  category: tool
  modality: [general]
  status: released
  repo: https://github.com/Oxford-Zeiss-Centre-of-Excellence/Wavu
  docs: https://oxford-zeiss-centre-of-excellence.github.io/Wavu/
  licence: GPL-3.0
  public: true
"""


def _data(tmp_path, name, text):
    d = tmp_path / "data"
    d.mkdir(exist_ok=True)
    (d / name).write_text(text, encoding="utf-8")
    return d


def test_good_software_passes(tmp_path):
    assert vd.validate_dir(_data(tmp_path, "software.yml", GOOD_SOFTWARE)) == []


def test_string_bool_rejected(tmp_path):
    bad = GOOD_SOFTWARE.replace("public: true", 'public: "yes"')
    assert vd.validate_dir(_data(tmp_path, "software.yml", bad))


def test_unknown_key_rejected(tmp_path):
    bad = GOOD_SOFTWARE + "  stars: 5\n"
    assert vd.validate_dir(_data(tmp_path, "software.yml", bad))


def test_missing_required_field_rejected(tmp_path):
    bad = GOOD_SOFTWARE.replace("  summary: Run isolated pixi Python scripts from Fiji, napari and VS Code.\n", "")
    assert vd.validate_dir(_data(tmp_path, "software.yml", bad))


def test_bad_enum_rejected(tmp_path):
    bad = GOOD_SOFTWARE.replace("status: released", "status: done")
    assert vd.validate_dir(_data(tmp_path, "software.yml", bad))


def test_in_development_must_not_link(tmp_path):
    bad = GOOD_SOFTWARE.replace("status: released", "status: in-development")
    errors = vd.validate_dir(_data(tmp_path, "software.yml", bad))
    assert any("no links" in e for e in errors)


def test_duplicate_names_rejected(tmp_path):
    assert vd.validate_dir(_data(tmp_path, "software.yml", GOOD_SOFTWARE + GOOD_SOFTWARE))


def test_unknown_file_rejected(tmp_path):
    assert vd.validate_dir(_data(tmp_path, "mystery.yml", "- a: 1\n"))


def test_public_person_needs_consent(tmp_path):
    person = """
- name: A Person
  role: Bioimage Analyst
  team: core
  consent: false
  public: true
"""
    errors = vd.validate_dir(_data(tmp_path, "people.yml", person))
    assert any("consent" in e for e in errors)


@pytest.mark.parametrize("name", ["software.yml", "people.yml"])
def test_repo_data_files_valid(name):
    from pathlib import Path
    d = Path(__file__).resolve().parents[1] / "data"
    assert vd.validate_dir(d) == []
