import hashlib
import json
import tracemalloc

from app import hyperframes as hf, recording_export, reconstruction, scene_pipeline
from app.files import digest
from app.media import prepare
from app.models import Brief

from test_hyperframes import fixture_video


def test_digest_matches_sha256_of_the_whole_file(tmp_path):
    path=tmp_path/'file.bin'
    for data in (b'',b'motion',bytes(range(256))*12289):
        path.write_bytes(data)
        assert digest(path)==digest(str(path))==hashlib.sha256(data).hexdigest()


def test_digest_does_not_load_the_file_into_memory(tmp_path):
    path=tmp_path/'large.bin'
    with path.open('wb') as stream:stream.truncate(64*1024*1024)
    tracemalloc.start()
    try:
        digest(path);peak=tracemalloc.get_traced_memory()[1]
    finally:tracemalloc.stop()
    assert peak<4*1024*1024


def test_every_renderer_uses_the_shared_digest():
    assert scene_pipeline.digest is recording_export.digest is reconstruction.digest is hf.digest is digest


def test_faithful_manifest_records_the_source_digest(tmp_path,monkeypatch):
    gsap=tmp_path/'runtime/node_modules/gsap/dist/gsap.min.js'
    gsap.parent.mkdir(parents=True);gsap.write_text('')
    monkeypatch.setattr(hf,'RUNTIME',tmp_path/'runtime')
    prepare(fixture_video(tmp_path),tmp_path,None,lambda *a:None,faithful=True)
    _,manifest=hf.write_project(tmp_path,Brief(mode='faithful'))
    source=hashlib.sha256((tmp_path/'source.mp4').read_bytes()).hexdigest()
    assert manifest['source_sha256']==source
    assert json.loads((tmp_path/'hyperframes/manifest.json').read_text(encoding='utf-8'))['source_sha256']==source
