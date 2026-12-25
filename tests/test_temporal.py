import threading

import cv2
import numpy as np
import pytest


def make_flash_video(path):
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*'MJPG'), 24, (96, 64))
    assert writer.isOpened()
    for index in range(48):
        writer.write(np.full((64, 96, 3), 255 if index == 5 else 0, np.uint8))
    writer.release()


def test_temporal_scan_captures_single_frame_effect_between_regular_samples(tmp_path):
    from app.media import scan_motion
    path = tmp_path / 'flash.avi'
    make_flash_video(path)
    result = scan_motion(path, threading.Event())
    assert result['decoded_frames'] == 48
    assert {5, 6}.issubset(result['visual_jump_frames'])
    assert {4, 5, 6, 7}.issubset(result['sample_frames'])
    assert result['sample_frames'] == sorted(set(result['sample_frames']))
    assert all(0 <= n < 48 for n in result['sample_frames'])


def test_temporal_scan_cancellation(tmp_path):
    from app.media import scan_motion
    from app.process import Cancelled
    path = tmp_path / 'flash.avi'
    make_flash_video(path)
    cancel = threading.Event()
    cancel.set()
    with pytest.raises(Cancelled):
        scan_motion(path, cancel)


def test_detailed_sampling_keeps_flash_neighbors_and_bounds(tmp_path):
    from app.media import scan_motion
    path=tmp_path/'detail.avi'
    make_flash_video(path)
    result=scan_motion(path,threading.Event(),budget=384)
    assert result['budget']==384
    assert {4,5,6,7}.issubset(result['sample_frames'])
    assert len(result['sample_frames'])<=min(384,result['decoded_frames'])
    with pytest.raises(ValueError):scan_motion(path,threading.Event(),budget=1000)


def test_review_preserves_observed_flash_even_when_plan_missed_it():
    from app.media import review_timestamps
    from app.models import Plan, Track
    plan = Plan(tracks=[Track(id='static', kind='rect', start=0, end=2)])
    times = review_timestamps({'duration': 2, 'fps': 24}, plan,
                             temporal={'visual_jump_frames': [5, 6]})
    assert {4/24, 5/24, 6/24, 7/24}.issubset(times)


def test_contact_sheet_keeps_frames_when_final_read_fails(tmp_path, monkeypatch):
    from PIL import Image
    from app.media import contact_sheets
    path = tmp_path / 'flash.avi'
    make_flash_video(path)
    real = cv2.VideoCapture

    class LastReadFails:
        def __init__(self, *args): self.cap = real(*args); self.reads = 0
        def set(self, *args): return self.cap.set(*args)
        def release(self): self.cap.release()
        def read(self):
            self.reads += 1
            return (False, None) if self.reads == 5 else self.cap.read()

    monkeypatch.setattr(cv2, 'VideoCapture', LastReadFails)
    sheets = contact_sheets(path, tmp_path / 'sheet', timestamps=[0, .25, .5, .75, 1])
    assert len(sheets) == 1
    with Image.open(sheets[0]) as sheet:
        assert sheet.size == (3 * 384, 2 * (256 + 26))


def test_contact_sheets_release_the_video_when_a_sheet_cannot_be_saved(tmp_path, monkeypatch):
    from app import media
    path = tmp_path / 'flash.avi'
    make_flash_video(path)
    released = []
    real = cv2.VideoCapture

    class Capture:
        def __init__(self, name): self.cap = real(name)
        def __getattr__(self, name): return getattr(self.cap, name)
        def release(self): released.append(True); self.cap.release()

    def full_disk(*args, **kwargs): raise OSError('No space left on device')

    monkeypatch.setattr(media.cv2, 'VideoCapture', Capture)
    monkeypatch.setattr(media.Image.Image, 'save', full_disk)
    with pytest.raises(OSError, match='No space left'):
        media.contact_sheets(path, tmp_path / 'sheet', count=12)
    assert released == [True]
