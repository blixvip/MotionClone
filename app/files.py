import hashlib
from pathlib import Path


def digest(path):
    """SHA-256 of a file, read in small blocks so a large video never sits in memory."""
    with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
