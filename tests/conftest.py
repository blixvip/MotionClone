"""Point the app at a throwaway data folder before any test imports app.server, so no run touches the real data/."""
import os
import tempfile

_data = tempfile.TemporaryDirectory(prefix='motionclone-tests-', ignore_cleanup_errors=True)
os.environ['FRAMEFORGE_DATA'] = _data.name
