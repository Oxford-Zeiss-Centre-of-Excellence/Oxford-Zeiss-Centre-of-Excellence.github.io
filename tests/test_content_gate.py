"""Content gate: generic leak patterns live in the script; specific sensitive
terms come only from the environment / a gitignored file and are never echoed."""
import check_public_content as gate


def _write(tmp_path, name, text):
    p = tmp_path / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def test_clean_tree_passes(tmp_path):
    _write(tmp_path, "docs/index.md", "# Bioimage analysis\nContact us via the form.\n")
    assert gate.scan([tmp_path], terms=[]) == []


def test_private_ip_fails(tmp_path):
    _write(tmp_path, "docs/a.md", "server at 10.12.3.4 and 192.168.1.20\n")
    rules = {f.rule for f in gate.scan([tmp_path], terms=[])}
    assert "private-ip" in rules


def test_host_port_fails(tmp_path):
    _write(tmp_path, "docs/a.md", "open http://somehost:8081/api\n")
    assert {f.rule for f in gate.scan([tmp_path], terms=[])} == {"host-port"}


def test_unlisted_ox_host_fails_but_allowlisted_passes(tmp_path):
    _write(tmp_path, "docs/a.md", "See https://www.kennedy.ox.ac.uk/ and box1.ndorms.ox.ac.uk\n")
    found = gate.scan([tmp_path], terms=[])
    assert [f.rule for f in found] == ["internal-host"]


def test_unlisted_email_fails(tmp_path):
    _write(tmp_path, "docs/a.md", "mail someone.private@example.org\n")
    assert {f.rule for f in gate.scan([tmp_path], terms=[])} == {"email"}


def test_placeholder_text_fails(tmp_path):
    _write(tmp_path, "data/x.yml", "summary: Lorem ipsum dolor\n")
    assert {f.rule for f in gate.scan([tmp_path], terms=[])} == {"placeholder"}


def test_vpn_marker_fails(tmp_path):
    _write(tmp_path, "overrides/main.html", "<a href='https://box.tail1234.ts.net'>x</a>\n")
    assert "vpn" in {f.rule for f in gate.scan([tmp_path], terms=[])}


def test_secret_term_fails_without_echoing_term(tmp_path, capsys):
    _write(tmp_path, "overrides/partials/footer.html", "built on Project-Nightjar data\n")
    found = gate.scan([tmp_path], terms=["project-nightjar"])
    assert [f.rule for f in found] == ["denylisted-term"]
    gate.report(found)
    out = capsys.readouterr()
    assert "nightjar" not in (out.out + out.err).lower()
    assert "footer.html:1" in out.out + out.err


def test_terms_loaded_from_env_and_local_file(tmp_path, monkeypatch):
    local = tmp_path / ".denylist.local"
    local.write_text("# comment\nalpha-term\n\n", encoding="utf-8")
    monkeypatch.setenv("CONTENT_DENYLIST", "beta-term\n gamma-term \n")
    assert sorted(gate.load_terms(local)) == ["alpha-term", "beta-term", "gamma-term"]


def test_binary_files_skipped(tmp_path):
    (tmp_path / "img.png").write_bytes(b"\x89PNG\x00 10.0.0.1 ")
    assert gate.scan([tmp_path], terms=[]) == []


def test_main_exit_code(tmp_path, monkeypatch):
    monkeypatch.delenv("CONTENT_DENYLIST", raising=False)
    _write(tmp_path, "ok.md", "fine\n")
    assert gate.main([str(tmp_path)]) == 0
    _write(tmp_path, "bad.md", "10.0.0.5\n")
    assert gate.main([str(tmp_path)]) == 1


def test_house_style_punctuation_fails(tmp_path):
    """House style: brackets, commas and slashes only; no middle dots or em/en dashes."""
    _write(tmp_path, "docs/a.md", "Bioimage Analysis · Oxford\n")
    _write(tmp_path, "docs/b.md", "one — two\n")
    _write(tmp_path, "docs/c.md", "9–12 tasks\n")
    found = gate.scan([tmp_path], terms=[])
    assert [f.rule for f in found] == ["punctuation"] * 3


def test_house_style_lightsheet_one_word(tmp_path):
    _write(tmp_path, "docs/a.md", "a light-sheet microscope\n")
    _write(tmp_path, "docs/b.md", "Light sheet data\n")
    _write(tmp_path, "docs/c.md", "lattice lightsheet is fine\n")
    found = gate.scan([tmp_path], terms=[])
    assert sorted(f.path.name for f in found if f.rule == "spelling") == ["a.md", "b.md"]
