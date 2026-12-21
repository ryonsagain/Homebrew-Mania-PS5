#!/usr/bin/env python3
"""Prepare a packaging-only PPSA99707 test ZIP from the verified v1.0.0 release."""
import argparse
import copy
import hashlib
import json
import pathlib
import re
import zipfile

OLD_ID = 'PPSA99007'
NEW_ID = 'PPSA99707'
EXPECTED_ZIP = '6c95f47153312eca28c667f5856372abd64bc748db538b7dc451e0ca7dce1b58'
EXPECTED_EBOOT = '4e3570972f4713e0102487a5449d59399f8de3ea439c13c5671f1e1a3590f219'
EXPECTED_MODULE = 'e6ff45d16adf687855cc3b33b0c8a4132b6504360b221e0a34c7e99fb3ba0036'
OUTPUT_NAME = 'Homebrew-Mania-PS5-v1.0.1-PPSA99707-Test.zip'

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def payload_hash(data):
    return hashlib.sha256(data).hexdigest()

def verify(condition, message):
    if not condition:
        raise SystemExit(message)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('original', type=pathlib.Path)
    p.add_argument('output', type=pathlib.Path, nargs='?')
    a = p.parse_args()
    src = a.original.resolve()
    out = (a.output or src.with_name(OUTPUT_NAME)).resolve()
    sidecar = out.with_name(out.name + '.sha256')
    tmp = out.with_name(out.name + '.partial')
    verify(not any(x.exists() for x in (out, sidecar, tmp)), 'Refusing to overwrite candidate files.')
    verify(digest(src) == EXPECTED_ZIP, 'Original ZIP SHA-256 mismatch; no changes made.')
    verify(re.fullmatch(r'[A-Z]{4}[0-9]{5}', NEW_ID), 'Invalid new title ID.')
    source_param = OLD_ID + '/sce_sys/param.json'
    dest_param = NEW_ID + '/sce_sys/param.json'
    print('Original release SHA-256: PASS')
    before_hashes = {}
    try:
        with zipfile.ZipFile(src) as z, zipfile.ZipFile(tmp, 'x') as dest:
            verify(z.testzip() is None, 'Original ZIP CRC failed.')
            verify(len(z.namelist()) == len(set(z.namelist())), 'Duplicate member in original ZIP.')
            before = json.loads(z.read(source_param))
            verify(before['titleId'] == OLD_ID and before['conceptId'] == '99007', 'Original metadata did not match.')
            verify(before['contentId'] == 'UP9000-PPSA99007_00-HMVIDEO0033R5001', 'Unexpected content ID.')
            verify(before['contentVersion'] == '01.000.000', 'Unexpected content version.')
            after = dict(before)
            after.update(titleId=NEW_ID, conceptId='99707',
                         contentId=before['contentId'].replace(OLD_ID, NEW_ID),
                         contentVersion='01.000.001')
            for item in z.infolist():
                name = item.filename
                verify(name.startswith(OLD_ID + '/'), 'Unexpected ZIP top-level folder.')
                verify(not any(k == '..' for k in name.split('/')), 'Unsafe ZIP member.')
                data = z.read(item)
                old_encodings = (OLD_ID.encode(), OLD_ID.encode('utf-16-le'), OLD_ID.encode('utf-16-be'))
                if name != source_param and not item.is_dir():
                    verify(not any(k in data for k in old_encodings), 'Unexpected embedded old title ID: ' + name)
                new = copy.copy(item)
                new.filename = NEW_ID + name[len(OLD_ID):]
                new.orig_filename = new.filename
                if name == source_param:
                    data = (json.dumps(after, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
                else:
                    before_hashes[new.filename] = payload_hash(data)
                dest.writestr(new, data)
        with zipfile.ZipFile(tmp) as z:
            verify(z.testzip() is None, 'New ZIP CRC failed.')
            verify(set(z.namelist()) == set(before_hashes) | {dest_param}, 'ZIP member set differs.')
            verify(len(z.namelist()) == len(before_hashes) + 1, 'Unexpected duplicate members.')
            for name, h in before_hashes.items():
                verify(payload_hash(z.read(name)) == h, 'Payload altered: ' + name)
            verify(json.loads(z.read(dest_param)) == after, 'New metadata mismatch.')
            verify(payload_hash(z.read(NEW_ID+'/eboot.bin')) == EXPECTED_EBOOT, 'eboot.bin identity mismatch.')
            verify(payload_hash(z.read(NEW_ID+'/sce_module/libc.prx')) == EXPECTED_MODULE, 'libc.prx identity mismatch.')
        tmp.rename(out)
        checksum = digest(out)
        with sidecar.open('x') as f:
            f.write(f'{checksum}  {out.name}\n')
        print(f'New title ID: {NEW_ID}')
        print('Metadata changes: titleId, conceptId, contentId, contentVersion')
        print(f'All other {len(before_hashes)} ZIP members byte-identical; executable and libc.prx unchanged.')
        print('ZIP CRC and metadata: PASS')
        print('Candidate:', out)
        print('SHA-256:', checksum)
        print('Hardware acceptance pending; original release preserved.')
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise

if __name__ == '__main__':
    main()
