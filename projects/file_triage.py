"""Read-only file metadata triage: hashes and heuristic flags, no execution."""
import argparse
import hashlib
from pathlib import Path

RISKY_EXTENSIONS = {'.exe', '.dll', '.scr', '.com', '.js', '.vbs', '.ps1', '.bat', '.cmd'}


def inspect(path: Path):
    if not path.is_file(): raise ValueError('Expected a regular file')
    digest = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''): digest.update(block)
    flags = []
    if path.suffix.lower() in RISKY_EXTENSIONS: flags.append('executable_or_script_extension')
    if path.stat().st_size == 0: flags.append('empty_file')
    return {'name': path.name, 'size_bytes': path.stat().st_size,
            'sha256': digest.hexdigest(), 'flags': flags or ['no_basic_heuristic_flags']}


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('path', type=Path); a = p.parse_args()
    print('Defensive metadata triage only; a clean result does not prove a file is safe.')
    for k, v in inspect(a.path).items(): print(f'{k}: {v}')

if __name__ == '__main__': main()
