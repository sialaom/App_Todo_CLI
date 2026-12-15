import pytest


@pytest.fixture(autouse=True)
def isolated_tasks_file(tmp_path, monkeypatch):
    """Run every test inside a temporary folder to protect the real tasks.json."""
    monkeypatch.chdir(tmp_path)
