import io
import os
import tempfile
import threading
import time
import zipfile
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from app import hyperframes, remotion, server
from app.models import Brief, Plan, Track


def _job(ident, mode):
    return dict(id=ident, name='Reference', brief=Brief(mode=mode).model_dump(), stage='Ready', events=[],
                status='complete', error=None, created=time.time(), cancel=threading.Event())


def _hyperframes_project(folder):
    project = folder / 'hyperframes'
    (project / 'assets').mkdir(parents=True)
    (project / 'vendor').mkdir()
    for name in ['index.html', 'hyperframes.json', 'package.json', 'manifest.json', 'README.md']:
        (project / name).write_text('{}')
    (project / 'assets' / 'source.mp4').write_bytes(b'fixture')
    (project / 'vendor' / 'gsap.min.js').write_text('//')


def _setup(tmp_path, monkeypatch, ident, mode):
    folder = tmp_path / ident
    folder.mkdir()
    monkeypatch.setattr(server, 'DATA', tmp_path)
    monkeypatch.setattr(server, 'JOBS', {ident: _job(ident, mode)})
    return folder, TestClient(server.app), {'X-Frameforge-Token': server.TOKEN}


def test_hyperframes_download_leaves_no_zip_in_project(tmp_path, monkeypatch):
    ident = 'd' * 12
    folder, client, headers = _setup(tmp_path, monkeypatch, ident, 'faithful')
    _hyperframes_project(folder)
    response = client.get(f'/api/jobs/{ident}/hyperframes', headers=headers)
    assert response.status_code == 200
    assert not list(folder.glob('*.zip')), f'zip left behind in project folder: {sorted(p.name for p in folder.glob("*.zip"))}'


def test_project_download_leaves_no_zip_in_project(tmp_path, monkeypatch):
    ident = 'e' * 12
    folder, client, headers = _setup(tmp_path, monkeypatch, ident, 'adapt')
    (folder / 'job.json').write_text('{}')
    (folder / 'project.zip').write_bytes(b'stale')
    response = client.get(f'/api/jobs/{ident}/export', headers=headers)
    assert response.status_code == 200
    assert zipfile.ZipFile(io.BytesIO(response.content)).testzip() is None
    assert not list(folder.glob('*.zip')), f'zip left behind in project folder: {sorted(p.name for p in folder.glob("*.zip"))}'


def test_unrelated_zip_in_project_is_kept(tmp_path, monkeypatch):
    ident = 'f' * 12
    folder, client, headers = _setup(tmp_path, monkeypatch, ident, 'faithful')
    _hyperframes_project(folder)
    (folder / 'my-notes.zip').write_bytes(b'user file')
    assert client.get(f'/api/jobs/{ident}/hyperframes', headers=headers).status_code == 200
    assert (folder / 'my-notes.zip').read_bytes() == b'user file'


def test_jobs_list_responds_while_remotion_export_is_building(tmp_path, monkeypatch):
    ident = 'a' * 12
    folder, client, headers = _setup(tmp_path, monkeypatch, ident, 'rebuild')
    plan = Plan(tracks=[Track(id='background', kind='rect')])
    (folder / 'plan.json').write_text(plan.model_dump_json(), encoding='utf-8')
    started, release = threading.Event(), threading.Event()

    def slow_export(folder, plan, brief):
        started.set()
        assert release.wait(10)
        fd, dest = tempfile.mkstemp(suffix='.zip')
        os.close(fd)
        with zipfile.ZipFile(dest, 'w') as archive:
            archive.writestr('README.md', 'x')
        return dest

    monkeypatch.setattr(remotion, 'export_project', slow_export)
    results = {}
    worker = threading.Thread(target=lambda: results.update(export=client.get(f'/api/jobs/{ident}/remotion', headers=headers)))
    worker.start()
    assert started.wait(10)
    lister = threading.Thread(target=lambda: results.update(jobs=client.get('/api/jobs', headers=headers)))
    lister.start()
    lister.join(5)
    responded = not lister.is_alive()
    release.set()
    worker.join(10)
    lister.join(10)
    assert responded, 'GET /api/jobs blocked while the Remotion export was building'
    assert results['jobs'].status_code == 200
    assert results['export'].status_code == 200
    assert not list(folder.glob('*.zip'))
    assert server.ACTIVE['id'] is None


def test_failed_export_removes_its_temp_zip(tmp_path, monkeypatch):
    ident = 'b' * 12
    folder = tmp_path / ident
    folder.mkdir()
    _hyperframes_project(folder)
    (folder / 'hyperframes' / 'vendor' / 'gsap.min.js').unlink()
    scratch = tmp_path / 'tmp'
    scratch.mkdir()
    monkeypatch.setattr(tempfile, 'tempdir', str(scratch))
    with pytest.raises(FileNotFoundError):
        hyperframes.export_project(folder)
    assert not list(scratch.glob('*.zip')), 'failed export left a temp ZIP behind'


def test_remotion_export_releases_slot_when_plan_is_malformed(tmp_path, monkeypatch):
    ident = 'c' * 12
    folder, _, headers = _setup(tmp_path, monkeypatch, ident, 'rebuild')
    (folder / 'plan.json').write_text('{not valid json', encoding='utf-8')
    client = TestClient(server.app, raise_server_exceptions=False)
    assert client.get(f'/api/jobs/{ident}/remotion', headers=headers).status_code == 500
    assert server.ACTIVE['id'] is None, 'failed Remotion export kept the job slot claimed'
