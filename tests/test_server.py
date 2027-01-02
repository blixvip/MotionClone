from fastapi.testclient import TestClient
from app.server import app, TOKEN

client=TestClient(app)


def test_local_app_has_security_headers():
    r=client.get('/')
    assert r.status_code==200
    assert r.headers['x-frame-options']=='DENY'
    assert "frame-ancestors 'none'" in r.headers['content-security-policy']


def test_showcase_and_workspace_routes_remain_separate():
    showcase=client.get('/')
    assert 'hero-title' in showcase.text
    assert '/static/showcase.css' in showcase.text
    workspace=client.get('/?workspace=1')
    assert 'id="create-form"' in workspace.text
    assert 'hero-title' not in workspace.text
    assert 'id="create-form"' in client.get('/?project=aaaaaaaaaaaa').text


def test_settings_and_support_are_present_in_local_and_hosted_workspace(monkeypatch):
    import app.server as server
    for hosted in (False, True):
        monkeypatch.setattr(server, 'HOSTED', hosted)
        response = client.get('/?workspace=1&settings=1')
        assert response.status_code == 200
        assert response.text.count('id="settings-dialog"') == 1
        assert 'id="open-settings"' in response.text
        assert '<!--ACCOUNT_SETTINGS-->' not in response.text
        header = response.text.split('</header>', 1)[0]
        assert 'https://buymeacoffee.com/blix' in header
        assert 'https://github.com/blixvip/MotionClone' in header


def test_mutation_requires_local_token():
    assert client.post('/api/jobs').status_code==403


def test_cross_origin_mutation_blocked_even_with_token():
    r=client.post('/api/jobs',headers={'X-Frameforge-Token':TOKEN,'Origin':'https://evil.example'})
    assert r.status_code==403


def test_dns_rebinding_host_blocked():
    assert client.get('/api/status',headers={'Host':'evil.example'}).status_code==403


def test_missing_video_rejected():
    assert client.post('/api/jobs',headers={'X-Frameforge-Token':TOKEN}).status_code==400


def test_no_arbitrary_local_file_reads():
    assert client.get('/media/aaaaaaaaaaaa/auth.json').status_code==404
    assert client.get('/media/aaaaaaaaaaaa/../../.codex/auth.json').status_code==404


def test_invalid_render_schema_rejected_before_job_execution():
    r=client.post('/api/jobs/aaaaaaaaaaaa/render',headers={'X-Frameforge-Token':TOKEN},json={'tracks':[{'id':'x','kind':'script'}]})
    assert r.status_code==422


def test_local_job_rejects_non_https_url_before_creating_project_folder(monkeypatch, tmp_path):
    import app.server as server

    monkeypatch.setattr(server, 'HOSTED', False)
    monkeypatch.setattr(server, 'DATA', tmp_path)
    response = client.post(
        '/api/jobs',
        headers={'X-Frameforge-Token': TOKEN},
        data={'url': 'http://example.com/clip.mp4'},
    )

    assert response.status_code == 422
    assert list(tmp_path.iterdir()) == []


def test_local_job_rejects_overlong_url_before_creating_project_folder(monkeypatch, tmp_path):
    import app.server as server

    monkeypatch.setattr(server, 'HOSTED', False)
    monkeypatch.setattr(server, 'DATA', tmp_path)
    url = 'https://example.com/' + 'a' * (2049 - len('https://example.com/'))

    response = client.post(
        '/api/jobs',
        headers={'X-Frameforge-Token': TOKEN},
        data={'url': url},
    )

    assert len(url) == 2049
    assert response.status_code == 422
    assert response.json()['detail'] == 'That video link is too long.'
    assert list(tmp_path.iterdir()) == []


def test_invalid_logo_cleans_up_project_folder(monkeypatch, tmp_path):
    import app.server as server

    monkeypatch.setattr(server, 'HOSTED', False)
    monkeypatch.setattr(server, 'DATA', tmp_path)
    response = client.post(
        '/api/jobs',
        headers={'X-Frameforge-Token': TOKEN},
        files={
            'video': ('clip.mp4', b'not really a video', 'video/mp4'),
            'logo': ('logo.png', b'not an image', 'image/png'),
        },
        data={'url': '', 'brand': 'Demo', 'instructions': '', 'mode': 'hyperframes'},
    )

    assert response.status_code == 400
    assert response.json()['detail'] == 'Use a PNG, JPEG or WebP logo up to 25 megapixels.'
    assert list(tmp_path.iterdir()) == []
    assert server.ACTIVE['id'] is None


def test_empty_video_upload_cleans_up_project_folder(monkeypatch, tmp_path):
    import app.server as server

    monkeypatch.setattr(server, 'HOSTED', False)
    monkeypatch.setattr(server, 'DATA', tmp_path)
    response = client.post(
        '/api/jobs',
        headers={'X-Frameforge-Token': TOKEN},
        files={'video': ('clip.mp4', b'', 'video/mp4')},
        data={'url': '', 'brand': 'Demo', 'instructions': '', 'mode': 'hyperframes'},
    )

    assert response.status_code == 400
    assert response.json()['detail'] == 'Uploaded file is empty.'
    assert list(tmp_path.iterdir()) == []
    assert server.ACTIVE['id'] is None


def test_default_name_uses_the_link_host_and_identifier():
    from app.server import default_name

    assert default_name('https://x.com/jack/status/20', '') == 'x.com/@jack'
    assert default_name('https://twitter.com/@jack', '') == 'twitter.com/@jack'
    assert default_name('https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=10s', '') == 'youtube.com · dQw4w9WgXcQ'
    assert default_name('https://youtu.be/dQw4w9WgXcQ', '') == 'youtu.be · dQw4w9WgXcQ'
    assert default_name('https://vimeo.com/76979871', '') == 'vimeo.com · 76979871'
    assert default_name('', 'holiday clip.mp4') == 'holiday clip'
    assert len(default_name('https://example.com/' + 'a' * 200, '')) == 160


def test_link_import_is_named_after_its_url(monkeypatch, tmp_path):
    from urllib.parse import urlparse
    import app.server as server

    monkeypatch.setattr(server, 'HOSTED', False)
    monkeypatch.setattr(server, 'DATA', tmp_path)
    monkeypatch.setattr(server, 'JOBS', {})
    monkeypatch.setattr(server, 'ACTIVE', {'id': None})
    monkeypatch.setattr(server, 'validate_url', lambda url: urlparse(url))
    monkeypatch.setattr(server.POOL, 'submit', lambda *args: None)

    response = client.post(
        '/api/jobs',
        headers={'X-Frameforge-Token': TOKEN},
        data={'url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ', 'brand': ''},
    )

    assert response.status_code == 200
    assert response.json()['name'] == 'youtube.com · dQw4w9WgXcQ'


def test_rerender_resets_stage_progress_and_start_time(monkeypatch, tmp_path):
    import threading
    import app.server as server

    monkeypatch.setattr(server, 'DATA', tmp_path)
    monkeypatch.setattr(server, 'JOBS', {})
    monkeypatch.setattr(server, 'ACTIVE', {'id': None})
    submitted = []
    monkeypatch.setattr(server.POOL, 'submit', lambda *args: submitted.append(args))
    folder = tmp_path / 'aaaaaaaaaaaa'
    folder.mkdir()
    (folder / 'media.json').write_text('{}', encoding='utf-8')
    server.JOBS['aaaaaaaaaaaa'] = {
        'id': 'aaaaaaaaaaaa', 'created': 1.0, 'name': 'Saved project', 'status': 'complete',
        'stage': 'Video ready', 'progress': 100, 'started': 1.0, 'url': '', 'events': [],
        'error': None, 'brief': {'mode': 'adapt'}, 'cancel': threading.Event(),
    }

    response = client.post(
        '/api/jobs/aaaaaaaaaaaa/render',
        headers={'X-Frameforge-Token': TOKEN},
        json={'tracks': [{'id': 'title', 'kind': 'text'}]},
    )

    job = response.json()
    assert response.status_code == 200
    assert job['status'] == 'queued'
    assert job['stage'] == 'Starting saved project'
    assert job['progress'] == 0
    assert job['started'] > 1.0
    assert submitted and submitted[0][0] is server.pipeline
