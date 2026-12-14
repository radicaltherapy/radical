import sys, tempfile, shutil, subprocess, unittest, json
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from production import package
import publish,forgeweb

class Release(unittest.TestCase):
 def test_selected_article(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder)
   content=root/'posts'
   content.mkdir()
   def git(*args):
    return subprocess.check_output(['git',*args],cwd=root,text=True)
   git('init','-q','-b','main')
   package(root/'public-site',content)
   git('add','public-site')
   git('commit','-qm','baseline')
   git('clone','-q','--bare','.',str(root/'remote.git'))
   for slug in ['fixture','private-draft']:
    meta=json.loads(next(forgeweb.CONTENT.glob('*.md')).read_text().split('---',2)[1])
    meta.update(slug=slug,title=slug,how_to=False,status='draft',published=None,summary='Example only')
    (content/(slug+'.md')).write_text('---\n'+json.dumps(meta)+'\n---\nTest body')
   with patch.object(publish,'REMOTE',str(root/'remote.git')),patch.object(forgeweb,'CONTENT',content):
    post=forgeweb.drafts()[0]
    post['confirm']='fixture'
    publish.publish(content,post)
    git('fetch','-q',str(root/'remote.git'),'main')
    files=git('ls-tree','-r','--name-only','FETCH_HEAD')
    self.assertIn('survival-kit/fixture/index.html',files)
    self.assertNotIn('private-draft',files)
    self.assertNotIn('draft.md',files)
    for f in ['sitemap.xml','survival-kit/feed.xml']:
     data=git('show','FETCH_HEAD:public-site/'+f)
     self.assertIn('/fixture/',data)
     self.assertNotIn('private-draft',data)
    self.assertEqual(forgeweb.drafts()[1]['status'],'draft')
