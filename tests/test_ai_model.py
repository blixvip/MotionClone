from app.ai import analyze


def test_analyze_passes_frameforge_model(tmp_path, monkeypatch):
    import app.ai as ai

    captured = {}
    monkeypatch.setenv('FRAMEFORGE_MODEL', 'test-model')
    monkeypatch.setattr(ai, 'auth_status', lambda: True)
    monkeypatch.setattr(ai, 'codex_command', lambda: ['codex'])

    def run_logged(args, prompt, log, **kwargs):
        captured['args'] = args
        (tmp_path / 'analysis.response.json').write_text('{"tracks":[{"id":"x","kind":"text"}]}', encoding='utf-8')

    monkeypatch.setattr('app.process.run_logged', run_logged)
    class Brief:
        sampling = 'standard'
        def model_dump_json(self): return '{}'

    analyze(tmp_path, {}, Brief(), [], None, lambda *args: None)
    assert captured['args'][captured['args'].index('--model') + 1] == 'test-model'
