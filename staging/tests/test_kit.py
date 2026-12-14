import sys,json,tempfile,unittest,re,subprocess
from pathlib import Path
from xml.etree import ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kit import build_kit,read_posts,P
class KitTests(unittest.TestCase):
 def test_default_excludes_drafts(self):
  with tempfile.TemporaryDirectory() as d:
   self.assertEqual(build_kit(Path(d)),[])
   self.assertEqual(ET.parse(Path(d)/'survival-kit/feed.xml').findall('.//item'),[])
   for p in read_posts():self.assertFalse((Path(d)/'survival-kit'/p['slug']/'index.html').exists())
 def test_review_then_default_removes_only_generated_drafts(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);visible=build_kit(root,True)
   self.assertEqual(len(visible),5)
   keep=root/'survival-kit/editor-note.txt';keep.write_text('Keep this file')
   for p in visible:
    page=(root/'survival-kit'/p['slug']/'index.html').read_text()
    self.assertIn('Editorial draft',page);self.assertIn('Proposed video outline',page)
    self.assertNotIn('<iframe',page)
   self.assertFalse(ET.parse(root/'survival-kit/feed.xml').findall('.//item'))
   build_kit(root,False)
   self.assertTrue(keep.exists())
   for p in visible:self.assertFalse((root/'survival-kit'/p['slug']/'index.html').exists())
 def test_published_fixture_only_in_feed(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);content=root/'content';content.mkdir()
   p=read_posts()[0];m={k:v for k,v in p.items() if k not in ['body','source','minutes']}
   m.update(status='published',published='2026-12-01',approved_at='2026-12-01')
   (content/(m['slug']+'.md')).write_text('---\n'+json.dumps(m)+'\n---\n\n## Fixture\nApproved test content.')
   draft=read_posts()[1];(content/draft['source'].name).write_text(draft['source'].read_text())
   build_kit(root/'out',True,content=content)
   items=ET.parse(root/'out/survival-kit/feed.xml').findall('.//item')
   self.assertEqual(len(items),1);self.assertEqual(items[0].findtext('title'),m['title'])
 def test_missing_publication_approval_fails(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);source=read_posts()[0]['source'];text=source.read_text().replace('"status": "draft"','"status": "published"',1)
   (root/source.name).write_text(text)
   with self.assertRaises(ValueError):read_posts(root)
 def test_cost_example_arithmetic(self):
  p=next(p for p in read_posts() if p['slug']=='local-versus-api-cost')
  code=re.search(r'```python\n(.*?)\n```',p['body'],re.S).group(1)
  result=subprocess.run([sys.executable,'-c',code],capture_output=True,text=True,check=True)
  self.assertIn('Local: 165.32; API: 133.40',result.stdout)
 def test_shell_examples_parse(self):
  for p in read_posts():
   for block in re.findall(r'```bash\n(.*?)\n```',p['body'],re.S):
    check=subprocess.run(['bash','-n'],input=block,text=True,capture_output=True)
    self.assertEqual(check.returncode,0,check.stderr)
if __name__=='__main__':unittest.main()
