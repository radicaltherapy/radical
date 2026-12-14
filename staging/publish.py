"""Publish one reviewed revision through the site's existing Pages workflow."""
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime, date
from zoneinfo import ZoneInfo
import json, shutil, subprocess, hashlib
from production import package

REMOTE = 'git@github.com:radicaltherapy/radical.git'

def git(repo,*args):
    result = subprocess.run(['git',*args],cwd=repo,text=True,capture_output=True,timeout=120)
    if result.returncode:
        raise ValueError('Git '+args[0]+' failed. Check SSH access and the current main branch. '+result.stderr[-300:])
    return result.stdout.strip()

def publish(content,data):
    paths = {p.stem:p for p in content.glob('*.md') if not p.is_symlink()}
    path = paths.get(data.get('slug'))
    if not path or data.get('confirm') != path.stem:
        raise ValueError('Confirm the selected article first.')
    original = path.read_text()
    if hashlib.sha256(original.encode()).hexdigest()!=data.get('revision'):
        raise ValueError('Draft changed. Reload and review the latest version.')
    _,raw,body=original.split('---',2)
    meta=json.loads(raw)
    today=datetime.now(ZoneInfo('America/Los_Angeles')).date()
    if meta['how_to']:
        tested=date.fromisoformat(data.get('tested') or '')
        if tested>today: raise ValueError('Enter the actual test date.')
        meta['last_tested']=tested.isoformat()
    meta.update(status='published',approved_at=str(today),published=meta.get('published') or str(today),updated=str(today),author_status='Approved for publication')
    text='---\n'+json.dumps(meta,ensure_ascii=False,indent=2)+'\n---'+body
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        # Build in isolation. Only differences from the previous public build may ship.
        copies=tmp/'content'
        shutil.copytree(content,copies)
        for saved in (content.parent/'approved').glob('*.md'):
            target=copies/saved.name
            if target.exists() and json.loads(target.read_text().split('---',2)[1])['status']=='draft':
                shutil.copyfile(saved,target)
        before=tmp/'before'
        package(before,copies)
        (copies/path.name).write_text(text)
        after=tmp/'after'
        package(after,copies)
        if not (after/'survival-kit'/path.stem/'index.html').is_file() or list(after.rglob('*.md')):
            raise ValueError('Invalid public article package.')
        git(tmp,'clone','--depth=1','--branch','main',REMOTE,'repo')
        repo=tmp/'repo'
        for file in after.rglob('*'):
            if not file.is_file():continue
            rel=file.relative_to(after)
            old=before/rel
            if old.exists() and old.read_bytes()==file.read_bytes():continue
            dest=repo/'public-site'/rel
            if dest.is_symlink() or not dest.resolve().is_relative_to((repo/'public-site').resolve()):
                raise ValueError('Unexpected release path.')
            if dest.exists() and dest.read_bytes()==file.read_bytes():continue
            if dest.exists()!=old.exists() or (old.exists() and dest.read_bytes()!=old.read_bytes()):
                raise ValueError(f'Production differs at {rel}. Sync before publishing.')
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(file,dest)
        if path.read_text()!=original:raise ValueError('Draft changed during build. Reload first.')
        git(repo,'add','--','public-site')
        if git(repo,'diff','--cached','--name-only'):
            git(repo,'commit','-m','Publish Survival Kit guide: '+path.stem)
            git(repo,'push','origin','HEAD:main')
        commit=git(repo,'rev-parse','HEAD')
        pending=path.with_suffix('.tmp')
        pending.write_text(text)
        pending.replace(path)
        return commit
