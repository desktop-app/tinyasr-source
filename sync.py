#!/usr/bin/env python3
# Replaces this mirror's copy of tinyasr with an upstream revision and
# commits it. Usage: python3 sync.py <upstream revision>

import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile

UPSTREAM = 'https://github.com/dkaraush/tinyasr.git'
PATHS = ['.gitignore', 'Cargo.toml', 'LICENSE', 'include', 'src']


def git(*args, cwd, output=False):
    result = subprocess.run(
        ['git', '-c', 'core.autocrlf=false', *args],
        cwd=cwd,
        check=True,
        stdout=subprocess.PIPE if output else None)
    return result.stdout


def main():
    if len(sys.argv) != 2:
        sys.exit('usage: sync.py <upstream revision>')
    mirror = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as temp:
        git('init', '-q', cwd=temp)
        git('remote', 'add', 'origin', UPSTREAM, cwd=temp)
        git('fetch', '-q', '--depth=1', '--filter=blob:none',
            'origin', sys.argv[1], cwd=temp)
        revision = git(
            'rev-parse', 'FETCH_HEAD', cwd=temp, output=True
        ).decode().strip()
        names = git(
            'ls-tree', '--name-only', 'FETCH_HEAD', cwd=temp, output=True
        ).decode().split()
        paths = [path for path in PATHS if path in names]
        archive = git(
            'archive', '--format=tar', 'FETCH_HEAD', '--', *paths,
            cwd=temp, output=True)
    for path in PATHS:
        target = os.path.join(mirror, path)
        if os.path.isdir(target):
            shutil.rmtree(target)
        elif os.path.exists(target):
            os.remove(target)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(mirror, filter='data')
    git('add', '-A', '--', *PATHS, cwd=mirror)
    git('commit', '-q', '-m',
        f'Sync with dkaraush/tinyasr at {revision}.', cwd=mirror)
    print(f'Committed dkaraush/tinyasr {revision}: push it, then move '
          'the submodule pin in tdesktop.')


if __name__ == '__main__':
    main()
