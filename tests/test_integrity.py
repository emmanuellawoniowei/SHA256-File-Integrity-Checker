import hashlib
import json

from hash_checker import hash_file, build_snapshot, check_folder

def test_hash_file(tmp_path):
    file = tmp_path / "file1.txt"
    file.write_text("Hello Cybersecurity")

    expected = hashlib.sha256(b"Hello Cybersecurity").hexdigest()

    assert hash_file(file) == expected

def test_build_snapshot(tmp_path):
    file = tmp_path / "file1.txt"
    file.write_text("Learning Python")

    snapshot = build_snapshot(tmp_path)

    assert "file1.txt" in snapshot

def test_build_snapshot_includes_subfolders(tmp_path):
    subfolder = tmp_path / "subfolder"
    subfolder.mkdir()

    file = subfolder / "file2.txt"
    file.write_text("File Integrity Testing")

    snapshot = build_snapshot(tmp_path)

    assert "subfolder/file2.txt" in snapshot

def test_added_file(tmp_path):
    baseline = {}
    (tmp_path / "file1.txt").write_text("New file")

    current = build_snapshot(tmp_path)

    added = set(current) - set(baseline)

    assert "file1.txt" in added

def test_modified_file(tmp_path):
    file = tmp_path / "file1.txt"
    file.write_text("Original content")

    baseline = build_snapshot(tmp_path)

    file.write_text("Modified content")

    current = build_snapshot(tmp_path)

    assert baseline["file1.txt"] != current["file1.txt"]

def test_deleted_file(tmp_path):
    file = tmp_path / "file1.txt"
    file.write_text("Original content")

    baseline = build_snapshot(tmp_path)

    file.unlink()

    current = build_snapshot(tmp_path)

    deleted = set(baseline) - set(current)

    assert "file1.txt" in deleted