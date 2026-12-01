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
    assert any("no repo link" in e for e in errors)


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


def test_person_email_must_look_like_an_email(tmp_path):
    person = """
- name: A Person
  role: Bioimage Analyst
  team: core
  email: not-an-email
  consent: true
  public: true
"""
    errors = vd.validate_dir(_data(tmp_path, "people.yml", person))
    assert any("email" in e for e in errors)


def test_person_email_optional_and_valid(tmp_path):
    person = """
- name: A Person
  role: Bioimage Analyst
  team: core
  email: a.person@example.ac.uk
  consent: true
  public: true
"""
    assert vd.validate_dir(_data(tmp_path, "people.yml", person)) == []


def test_software_image_must_exist(tmp_path):
    bad = GOOD_SOFTWARE.replace("  public: true\n", "  image: assets/img/software/missing.png\n  public: true\n")
    errors = vd.validate_dir(_data(tmp_path, "software.yml", bad), docs_dir=tmp_path / "docs")
    assert any("image" in e and "not found" in e for e in errors)


def test_software_image_found(tmp_path):
    (tmp_path / "docs/assets/img/software").mkdir(parents=True)
    (tmp_path / "docs/assets/img/software/wavu.svg").write_text("<svg/>")
    good = GOOD_SOFTWARE.replace("  public: true\n", "  image: assets/img/software/wavu.svg\n  public: true\n")
    assert vd.validate_dir(_data(tmp_path, "software.yml", good), docs_dir=tmp_path / "docs") == []


def test_software_org_enum(tmp_path):
    bad = GOOD_SOFTWARE.replace("  public: true\n", "  org: elsewhere\n  public: true\n")
    assert vd.validate_dir(_data(tmp_path, "software.yml", bad))
    ok = GOOD_SOFTWARE.replace("  public: true\n", "  org: bpi\n  public: true\n")
    assert vd.validate_dir(_data(tmp_path, "software.yml", ok)) == []


def test_in_development_may_link_public_docs_but_not_repo(tmp_path):
    wip = """
- name: Tool
  summary: A tool.
  category: tool
  modality: [general]
  status: in-development
  docs: https://example.org/docs/
  public: true
"""
    assert vd.validate_dir(_data(tmp_path, "software.yml", wip)) == []
    with_repo = wip.replace("  public: true\n", "  repo: https://github.com/x/y\n  public: true\n")
    errors = vd.validate_dir(_data(tmp_path, "software.yml", with_repo))
    assert any("no repo link" in e for e in errors)
