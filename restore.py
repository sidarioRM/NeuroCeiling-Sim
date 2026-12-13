"""Restore and verify the complete NeuroCeiling-Sim backup using Python 3.10+."""
from pathlib import Path
import argparse
import hashlib
import json
import tempfile
import zipfile


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path.cwd())
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / 'BACKUP_SHA256.json').read_text())
    destination = args.output.resolve()
    target = destination / 'NeuroCeiling-Sim'
    if target.exists():
        raise SystemExit(f'Destination already exists: {target}. Choose a new --output directory.')
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        archive = Path(work) / 'complete.zip'
        with archive.open('wb') as output:
            for entry in manifest['parts']:
                part = root / entry['file']
                if not part.is_file() or part.stat().st_size != entry['bytes'] or digest(part) != entry['sha256']:
                    raise SystemExit(f'Missing or damaged part: {part.name}')
                with part.open('rb') as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                        output.write(chunk)
        if digest(archive) != manifest['archive_sha256']:
            raise SystemExit('Archive checksum mismatch.')
        with zipfile.ZipFile(archive) as bundle:
            expected = {'NeuroCeiling-Sim/' + name for name in manifest['files']}
            if set(bundle.namelist()) != expected:
                raise SystemExit('Unexpected archive contents.')
            for name in bundle.namelist():
                path = (destination / name).resolve()
                if target not in path.parents:
                    raise SystemExit('Unsafe archive path.')
            bundle.extractall(destination)
        for name, expected_hash in manifest['files'].items():
            if digest(target / name) != expected_hash:
                raise SystemExit(f'Restored file checksum mismatch: {name}')
    print(f"Restored and verified {manifest['file_count']} files to {target}")


if __name__ == '__main__':
    main()
