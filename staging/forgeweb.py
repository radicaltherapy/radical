"""Local ForgeWeb adapter: edit canonical drafts, publish a selected saved revision."""
from pathlib import Path
import hashlib, json, os, sys, importlib.util, secrets
from datetime import datetime
from zoneinfo import ZoneInfo
from http.server import HTTPServer
from urllib.parse import urlparse
from build import build
from publish import publish
P = Path(__file__).resolve().parent
CONTENT = P / 'content/posts'

def revision(text):
    return hashlib.sha256(text.encode()).hexdigest()

def drafts():
    result = []
    for path in sorted(CONTENT.glob('*.md')):
        text = path.read_text()
        _, raw, body = text.split('---', 2)
        metadata = json.loads(raw)
        result.append(dict(status=metadata["status"],how_to=metadata["how_to"],tested=metadata.get("last_tested"),slug=path.stem, title=metadata['title'], summary=metadata['summary'], body=body.strip(), revision=revision(text)))
    return result

def save_draft(data):
    slug = data.get('slug')
    paths = {p.stem:p for p in CONTENT.glob('*.md')}
    if slug not in paths:
        raise ValueError('Unknown article')
    path = paths[slug]
    original = path.read_text()
    if data.get('revision') != revision(original):
        raise ValueError('This draft changed since you opened it. Reload before saving.')
    _, raw, _ = original.split('---', 2)
    metadata = json.loads(raw)
    if metadata['status']=='published':
        archive=CONTENT.parent/'approved'
        archive.mkdir(exist_ok=True)
        (archive/path.name).write_text(original)
        metadata.update(status='draft',approved_at=None)
    for field in ['title','summary','body']:
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f'{field} cannot be empty')
    metadata.update(title=data['title'].strip(), summary=data['summary'].strip(), author='Gregory Lind', updated=datetime.now(ZoneInfo('America/Los_Angeles')).date().isoformat())
    text = '---\n'+json.dumps(metadata, ensure_ascii=False, indent=2)+'\n---\n\n'+data['body'].strip()+'\n'
    temporary = path.with_suffix('.tmp')
    temporary.write_text(text)
    temporary.replace(path)
    try:
        build(include_drafts=True)
    except Exception:
        path.write_text(original)
        build(include_drafts=True)
        raise
    return revision(text)

def main():
    admin = P.parent / 'ForgeWeb/admin'
    if not (admin/'file-api.py').exists():
        raise SystemExit('ForgeWeb/admin/file-api.py is required alongside staging.')
    sys.path.insert(0,str(admin))
    spec = importlib.util.spec_from_file_location('forgeweb_api', admin/'file-api.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    os.environ['WEBSITE_ROOT'] = str(P)
    token = secrets.token_urlsafe(32)
    class Handler(module.ForgeWebHandler):
        def _initialize_repo(self):
            pass
        def reply(self, value, status=200, mime='application/json'):
            payload = (json.dumps(value) if mime=='application/json' else value).encode()
            self.send_response(status)
            self.send_header('Content-Type',mime+'; charset=utf-8')
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Frame-Options','DENY')
            self.send_header('Content-Length',str(len(payload)))
            self.end_headers(); self.wfile.write(payload)
        def serve_file(self,file_path):
            import mimetypes
            self.send_response(200)
            self.send_header('Content-Type',mimetypes.guess_type(file_path)[0] or 'application/octet-stream')
            self.send_header('Content-Security-Policy',"script-src 'self'; connect-src 'none'; form-action 'none'; object-src 'none'; base-uri 'none'")
            self.send_header('Cache-Control','no-store')
            self.end_headers()
            self.wfile.write(Path(file_path).read_bytes())
        def do_GET(self):
            if self.headers.get('Host') != '127.0.0.1:8417':
                return self.reply({'error':'Use http://127.0.0.1:8417'},403)
            path=urlparse(self.path).path
            if path in ['/admin/','/admin/index.html','/admin/articles-manager.html','/admin/editor.html','/admin/survival-kit']:
                return self.reply((P/'forgeweb-editor.html').read_text().replace('@@TOKEN@@',token),mime='text/html')
            if path=='/api/survival-kit':
                return self.reply(drafts())
            # Serve only the generated preview and assets, never source/admin server files.
            relative=path.lstrip('/')
            target=(P/relative).resolve()
            if target.is_dir(): target=target/'index.html'
            allowed=relative.startswith(('assets/','survival-kit/','teams/','book/','blog/')) or relative in ['', 'index.html','book.html','review.html']
            if '..' not in Path(relative).parts and allowed and target.resolve().is_relative_to(P) and target.is_file() and target.suffix in ['.html','.css','.js','.svg','.png','.jpg','.woff2','.ttf','.xml','.md']:
                return self.serve_file(str(target))
            self.send_error(404)
        def do_POST(self):
            if self.headers.get('Host')!='127.0.0.1:8417' or self.headers.get('X-Editor-Token')!=token:
                return self.reply({'error':'Invalid editor session'},403)
            if self.path not in ['/api/survival-kit','/api/publish']: return self.send_error(404)
            if self.headers.get('Origin')!='http://127.0.0.1:8417':return self.send_error(403)
            try:
                size=int(self.headers.get('Content-Length','0'))
                if not 0<size<500000: raise ValueError('Invalid request size')
                data=json.loads(self.rfile.read(size))
                if self.path=='/api/publish':
                    commit=publish(CONTENT,data)
                    build(include_drafts=True)
                    return self.reply({'commit':commit})
                self.reply({'revision':save_draft(data)})
            except (ValueError,KeyError) as error: self.reply({'error':str(error)},400)
            except Exception: self.reply({'error':'Save failed. Check the server log; retry after reloading.'},500)
        def do_OPTIONS(self): self.send_error(405)
    print('ForgeWeb Survival Kit editor: http://127.0.0.1:8417/admin/',flush=True)
    HTTPServer(('127.0.0.1',8417),Handler).serve_forever()

if __name__=='__main__': main()
