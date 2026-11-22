"""Download and verify the two public archives. Run from any directory."""
from pathlib import Path
import hashlib
import json
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
RAW.mkdir(exist_ok=True)
FILES = [
    ("ais.zip", "1167595", "[P1] AIS Data.zip", "90bec666a3c3474e18bb57676348b655"),
    ("MaritimeCompositeEvents.tar.gz", "2557290", "MaritimeCompositeEvents.tar.gz",
     "05e23621b87fcec211a7ff4ed4397b94"),
]
manifest = []
for local, record, remote, expected in FILES:
    url = f"https://zenodo.org/records/{record}/files/{urllib.parse.quote(remote)}?download=1"
    path = RAW / local
    if not path.exists():
        partial = path.with_suffix(path.suffix + ".part")
        urllib.request.urlretrieve(url, partial)
        partial.replace(path)
    with path.open("rb") as stream:
        checksum = hashlib.file_digest(stream, "md5").hexdigest()
    if checksum != expected:
        raise ValueError(f"Checksum mismatch for {local}")
    manifest.append(dict(file=local, source=url, bytes=path.stat().st_size, md5=checksum))
(ROOT / "sources.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print("Both source checksums verified.")
