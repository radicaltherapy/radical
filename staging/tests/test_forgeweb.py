import sys, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import forgeweb
class EditorTests(unittest.TestCase):
 def test_roundtrip_preserves_metadata_and_draft_status(self):
  source=next(forgeweb.CONTENT.glob('*.md'))
  with tempfile.TemporaryDirectory() as directory:
   target=Path(directory)/source.name;target.write_text(source.read_text())
   with patch.object(forgeweb,'CONTENT',Path(directory)),patch.object(forgeweb,'build') as build:
    post=forgeweb.drafts()[0];before=json.loads(target.read_text().split('---',2)[1]);post['body']+='\n\nMy own words.'
    forgeweb.save_draft(post);after=json.loads(target.read_text().split('---',2)[1])
    self.assertEqual(after['video'],before['video']);self.assertEqual(after['status'],'draft');self.assertEqual(after['author'],'Gregory Lind');self.assertIn('My own words.',target.read_text());build.assert_called_once_with(include_drafts=True)
    with self.assertRaises(ValueError):forgeweb.save_draft(post)
    post['slug']='../../index'
    with self.assertRaises(ValueError):forgeweb.save_draft(post)
 def test_build_failure_restores_source(self):
  source=next(forgeweb.CONTENT.glob('*.md'))
  with tempfile.TemporaryDirectory() as directory:
   target=Path(directory)/source.name;target.write_text(source.read_text());original=target.read_text()
   with patch.object(forgeweb,'CONTENT',Path(directory)),patch.object(forgeweb,'build',side_effect=[RuntimeError('failure'),None]):
    post=forgeweb.drafts()[0];post['body']+='\nNew words'
    with self.assertRaises(RuntimeError):forgeweb.save_draft(post)
    self.assertEqual(original,target.read_text())
