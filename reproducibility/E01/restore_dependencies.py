#!/usr/bin/env python3
"""Restore the 15 frozen ANN inputs from a release archive, without fitting models."""
import argparse,csv,hashlib,os,shutil,tempfile,zipfile
from pathlib import Path

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()

def restore(archive,root,manifest):
    rows=list(csv.DictReader(manifest.open(encoding='utf-8',newline='')))
    expected={r['Path']:r for r in rows}
    if len(rows)!=15 or len(expected)!=15: raise ValueError('Expected 15 distinct dependencies')
    for n in expected:
        p=Path(n)
        if p.is_absolute() or '..' in p.parts or not n.startswith('output/ann_improvement/E01_joint_tuning/') or '\\' in n: raise ValueError('Unsafe manifest path: '+n)
    with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory(prefix='e01-restore-',dir=root) as tmp:
        names=z.namelist()
        if len(names)!=len(expected) or set(names)!=set(expected): raise ValueError('Archive does not contain exactly the 15 manifest files')
        for n,r in expected.items():
            dest=root/n
            if not dest.resolve().is_relative_to(root.resolve()): raise ValueError('Destination escapes repository: '+n)
            if dest.exists() and (not dest.is_file() or dest.stat().st_size!=int(r['Bytes']) or sha(dest)!=r['SHA256']): raise ValueError('Existing file differs; preserve it before restoring: '+n)
            if z.getinfo(n).file_size!=int(r['Bytes']):raise ValueError('Unexpected archive member size: '+n)
            p=Path(tmp)/n;p.parent.mkdir(parents=True,exist_ok=True)
            with z.open(n) as f,p.open('wb') as g:shutil.copyfileobj(f,g)
            if sha(p)!=r['SHA256']: raise ValueError('SHA-256 mismatch: '+n)
        # All files verified before installing any. Do not overwrite existing files.
        count=0
        for n,r in expected.items():
            dest=root/n
            if not dest.exists():
                dest.parent.mkdir(parents=True,exist_ok=True)
                with dest.open('xb') as g,(Path(tmp)/n).open('rb') as f:shutil.copyfileobj(f,g)
                count+=1
        if any(sha(root/n)!=r['SHA256'] for n,r in expected.items()):raise ValueError('Post-restore hash mismatch')
        print(f'E01_DEPENDENCIES_VERIFIED=15; NEW_FILES={count}; TRAINING_CALLS=0')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('archive',type=Path);args=ap.parse_args()
    root=Path(__file__).resolve().parents[2]
    if Path.cwd().resolve()!=root:raise SystemExit('Run from the repository root')
    manifest=Path(__file__).with_name('publication_dependencies.csv')
    restore(args.archive.resolve(),root,manifest)
if __name__=='__main__':main()
