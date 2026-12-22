"""A failed or cancelled render must not leave frame folders or partial files behind."""
import threading
from pathlib import Path

import pytest

from app import editor, hyperframes as hf, reconstruction as rebuild
from app.models import Brief
from app.process import Cancelled

META = dict(width=160, height=90, fps=24, duration=1, audio=False)


def fake_frames(args, *_):
    frames = Path(args[args.index('--output') + 1]) if '--output' in args else None
    if frames:
        frames.mkdir()
        (frames / 'frame_000001.png').write_bytes(b'png')


def fake_ffmpeg(args, **_):
    Path(args[-1]).write_bytes(b'video')


def failing_mux(args, **_):
    fake_ffmpeg(args)
    if '1:a:0' in args:
        raise Cancelled('Cancelled')


def fail(error):
    def raiser(*args, **kwargs):
        raise error
    return raiser


def leftovers(folder):
    patterns = ('*frames-*', '*.pending.mp4', 'frames.concat.txt', 'edit-part*')
    return sorted(p.name for pattern in patterns for p in folder.glob(pattern))


@pytest.mark.parametrize('stage', ['render', 'verify'])
def test_hyperframes_render_cleans_up_after_failure(tmp_path, monkeypatch, stage):
    monkeypatch.setattr(hf, 'CLI', Path(__file__))
    monkeypatch.setattr(hf, 'write_project', lambda *a: (tmp_path, {'fps': '24/1', 'frames': 1, 'audio': False}))
    monkeypatch.setattr(hf, 'run', fake_ffmpeg)

    def cli(args, *rest):
        fake_frames(args)
        if stage == 'render' and args[0] == 'render':
            raise Cancelled('Cancelled')
    monkeypatch.setattr(hf, 'run_cli', cli)
    monkeypatch.setattr(hf, 'verify', fail(ValueError('did not match')))

    with pytest.raises(Cancelled if stage == 'render' else ValueError):
        hf.render(tmp_path, Brief(mode='faithful'), threading.Event(), lambda *a: None)

    assert leftovers(tmp_path) == []


@pytest.mark.parametrize('stage', ['render', 'verify'])
def test_rebuild_render_cleans_up_after_failure(tmp_path, monkeypatch, stage):
    monkeypatch.setattr(rebuild, 'probe', lambda *a: META)
    monkeypatch.setattr(rebuild, 'audit_project', lambda *a: {})
    monkeypatch.setattr(rebuild, 'fingerprint', lambda *a: 'key')
    monkeypatch.setattr(rebuild, 'frame_info', lambda *a: (1, '24/1'))
    monkeypatch.setattr(rebuild, 'run', fake_ffmpeg)

    def cli(args, *rest):
        fake_frames(args)
        if stage == 'render':
            raise TimeoutError('timed out')
    monkeypatch.setattr(rebuild, 'run_cli', cli)
    monkeypatch.setattr(rebuild, 'compare_frames', fail(ValueError('did not match')))

    with pytest.raises(TimeoutError if stage == 'render' else ValueError):
        rebuild.render(tmp_path, Brief(mode='hyperframes'), threading.Event(), lambda *a: None)

    assert leftovers(tmp_path) == []


@pytest.mark.parametrize('failing_call', [2, 3])
def test_editor_assemble_cleans_up_after_failure(tmp_path, monkeypatch, failing_call):
    monkeypatch.setattr(editor, 'probe', lambda *a: META)
    calls = []

    def ffmpeg(args, **kwargs):
        fake_ffmpeg(args)
        calls.append(args)
        if len(calls) == failing_call:
            raise Cancelled('Cancelled')
    monkeypatch.setattr(editor, 'run', ffmpeg)
    segment = editor.Segment(project='a' * 12, start=0, end=.5)
    edit = editor.Edit(segments=[segment, segment])

    with pytest.raises(Cancelled):
        editor.assemble(edit, tmp_path, tmp_path, threading.Event(), lambda *a: None)

    assert leftovers(tmp_path) == []


def test_hyperframes_render_cleans_up_after_failed_audio_mux(tmp_path, monkeypatch):
    monkeypatch.setattr(hf, 'CLI', Path(__file__))
    monkeypatch.setattr(hf, 'write_project', lambda *a: (tmp_path, {'fps': '24/1', 'frames': 1, 'audio': True}))
    monkeypatch.setattr(hf, 'run', failing_mux)
    monkeypatch.setattr(hf, 'run_cli', fake_frames)

    with pytest.raises(Cancelled):
        hf.render(tmp_path, Brief(mode='faithful'), threading.Event(), lambda *a: None)

    assert leftovers(tmp_path) == []


def test_rebuild_render_cleans_up_after_failed_audio_mux(tmp_path, monkeypatch):
    monkeypatch.setattr(rebuild, 'probe', lambda *a: {**META, 'audio': True})
    monkeypatch.setattr(rebuild, 'audit_project', lambda *a: {})
    monkeypatch.setattr(rebuild, 'fingerprint', lambda *a: 'key')
    monkeypatch.setattr(rebuild, 'frame_info', lambda *a: (1, '24/1'))
    monkeypatch.setattr(rebuild, 'run', failing_mux)
    monkeypatch.setattr(rebuild, 'run_cli', fake_frames)

    with pytest.raises(Cancelled):
        rebuild.render(tmp_path, Brief(mode='hyperframes', keep_audio=True), threading.Event(), lambda *a: None)

    assert leftovers(tmp_path) == []
