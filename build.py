"""Build from an immutable ubuntu/yaru revision using only Python's stdlib."""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import time
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
# Windows scheme order through Hand. Use upstream regular files, never symlinks.
FILES = """default.cur help.cur progress.ani wait.ani crosshair.cur text.cur
pencil.cur not-allowed.cur row-resize.cur col-resize.cur size_fdiag.cur
size_bdiag.cur fleur.cur up-arrow.cur pointer.cur""".split()
NAME = 'Yaru-Cursors-Windows'


def fetch(url, headers=None):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}),
                                        timeout=45) as response:
                return response.read()
        except OSError:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def validate_cur(data):
    zero, kind, count = struct.unpack_from('<HHH', data)
    if zero or kind != 2 or not count:
        raise ValueError('Invalid CUR header')
    for i in range(count):
        w, h, x, y, size, offset = struct.unpack_from('<BB2xHHII', data, 6 + i * 16)
        if (x >= (w or 256) or y >= (h or 256) or not size
                or offset < 6 + count * 16 or offset + size > len(data)):
            raise ValueError('Invalid image bounds or hotspot')


def chunks(data):
    pos = 0
    while pos < len(data):
        kind, size = struct.unpack_from('<4sI', data, pos)
        pos += 8
        if pos + size + size % 2 > len(data):
            raise ValueError('Truncated RIFF chunk')
        yield kind, data[pos:pos + size]
        pos += size + size % 2


def validate_ani(data):
    (kind, body), = chunks(data)
    if kind != b'RIFF' or body[:4] != b'ACON':
        raise ValueError('Invalid ANI')
    frames = []
    count = 0
    for key, part in chunks(body[4:]):
        if key == b'anih':
            count = struct.unpack_from('<I', part, 4)[0]
        if key == b'LIST' and part[:4] == b'fram':
            frames.extend(v for k, v in chunks(part[4:]) if k == b'icon')
    if count < 2 or len(frames) != count:
        raise ValueError('Invalid frame count')
    for frame in frames:
        validate_cur(frame)


def make_inf(*, uninstall=False):
    directory = rf'Cursors\{NAME}'
    paths = [rf'%10%\{directory}\{name}' for name in FILES]
    paths.extend([r'%10%\Cursors\aero_pin.cur', r'%10%\Cursors\aero_person.cur'])
    entry = r'HKCU,"Control Panel\Cursors\Schemes","Yaru (INF)"'
    if not uninstall:
        entry += ',0,"' + ','.join(paths) + '"'
    lines = [
        '[Version]', 'Signature="$Windows NT$"', '',
        '[DefaultInstall]',
        'DelFiles=CursorFiles' if uninstall else 'CopyFiles=CursorFiles',
        'DelReg=Scheme' if uninstall else 'AddReg=Scheme', '',
        '[DestinationDirs]', f'CursorFiles=10,"{directory}"', '',
        '[CursorFiles]', *FILES, '',
        '[Scheme]', entry, '',
    ]
    return '\r\n'.join(lines).encode('ascii')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--sha')
    args = parser.parse_args()
    token = os.getenv('GH_TOKEN')
    sha = args.sha or json.loads(fetch(
        'https://api.github.com/repos/ubuntu/yaru/commits/master',
        {'Authorization': 'Bearer ' + token} if token else {}))['sha']
    if not re.fullmatch('[0-9a-f]{40}', sha):
        raise ValueError('Expected full upstream commit SHA')
    print('ubuntu/yaru', sha, flush=True)

    def download(name):
        path = 'Yaru/cursors/' + name if name in FILES else name
        data = fetch(f'https://raw.githubusercontent.com/ubuntu/yaru/{sha}/icons/{path}')
        if name in FILES:
            (validate_ani if name.endswith('.ani') else validate_cur)(data)
        elif len(data) < 100:
            raise ValueError(name)
        return data

    names = FILES + ['COPYING', 'LICENSE_CCBYSA', 'LICENSE_GPL3']
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        assets = dict(zip(names, pool.map(download, names)))
    assets['install.inf'] = make_inf()
    assets['uninstall.inf'] = make_inf(uninstall=True)
    assets['scheme.txt'] = ('\r\n'.join(FILES) + '\r\n').encode()
    for name in ['install.ps1', 'uninstall.ps1', 'README.md']:
        assets[name] = (ROOT / name).read_text(encoding='utf8').replace('\n', '\r\n').encode()
    digest = hashlib.sha256()
    for name, data in sorted(assets.items()):
        digest.update(name.encode() + b'\0' + hashlib.sha256(data).digest())
    fingerprint = digest.hexdigest()
    assets['SOURCE.txt'] = f'Yaru Icons - https://snwh.org/\r\nhttps://github.com/ubuntu/yaru/tree/{sha}/icons\r\n'.encode()
    out = ROOT / 'dist'
    out.mkdir(exist_ok=True)
    archive = out / (NAME + '.zip')
    with zipfile.ZipFile(archive, 'w') as z:
        for name, data in sorted(assets.items()):
            z.writestr(zipfile.ZipInfo(NAME + '/' + name), data, zipfile.ZIP_DEFLATED)
    checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
    (out / (archive.name + '.sha256')).write_text(f'{checksum}  {archive.name}\n', newline="\n")
    print('Payload', fingerprint)
    if os.getenv('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a') as f:
            print(f'sha={sha}\nfingerprint={fingerprint}', file=f)


if __name__ == '__main__':
    main()
