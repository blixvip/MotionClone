import json
import os
import subprocess
import sys
from pathlib import Path
from fastapi.testclient import TestClient
from app import server

ROOT = Path(__file__).resolve().parents[1]


def test_importing_the_server_leaves_the_data_folder_alone(tmp_path):
    data = tmp_path / 'data'
    subprocess.run([sys.executable, '-c', 'import app.server'], cwd=ROOT, check=True, timeout=60,
                   env={**os.environ, 'FRAMEFORGE_DATA': str(data)})
    assert not data.exists()


def test_starting_the_server_creates_the_data_folder_and_loads_saved_projects(tmp_path, monkeypatch):
    monkeypatch.setattr(server, 'DATA', tmp_path / 'data')
    monkeypatch.setattr(server, 'JOBS', {})
    with TestClient(server.app):
        assert server.DATA.is_dir()
        assert server.JOBS == {}
    folder = server.DATA / ('a' * 12)
    folder.mkdir()
    (folder / 'job.json').write_text(json.dumps({'id': folder.name, 'status': 'running'}), encoding='utf-8')
    with TestClient(server.app):
        assert server.JOBS[folder.name]['status'] == 'interrupted'
