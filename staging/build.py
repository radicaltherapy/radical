from pathlib import Path
import argparse
from layout import render_page
from kit import build_kit
P=Path(__file__).parent

def build(output=P, include_drafts=False, site_url='http://127.0.0.1:4173/staging', content=P/'content/posts'):
 output=Path(output); output.mkdir(parents=True,exist_ok=True)
 import shutil
 (output/'assets/img').mkdir(parents=True,exist_ok=True)
 shutil.copy2(P.parent/'assets/img/cover.png',output/'assets/img/cover.png')
 (output/'book.html').write_text(render_page('Radical Therapy for Software Development Teams',(P/'src/book.html').read_text(),'./','book'))
 (output/'book').mkdir(exist_ok=True)
 (output/'book/index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=../book.html"><title>Book</title><a href="../book.html">Radical Therapy for Software Development Teams</a></html>')
 (output/'blog').mkdir(exist_ok=True)
 (output/'blog/index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=../survival-kit/"><title>Survival Kit</title><a href="../survival-kit/">How to Survive the AI Apocalypse</a></html>')
 posts=build_kit(output,include_drafts,site_url,content)
 for name in ['home','teams']:
  base='./' if name=='home' else '../'
  body=(P/'src'/f'{name}.html').read_text().replace('@@BASE@@',base)
  title='Useful automation. On your terms.' if name=='home' else 'Open, transparent teams with local AI'
  target=output/'index.html' if name=='home' else output/'teams/index.html'
  target.parent.mkdir(parents=True,exist_ok=True)
  target.write_text(render_page(title,body,base,name))
 print(f'Built local staging pages and {len(posts)} Survival Kit posts. Draft review: {include_drafts}. Nothing published.')
 return posts

if __name__=='__main__':
 parser=argparse.ArgumentParser(description='Local static builder; never deploys. Drafts excluded unless explicitly requested.')
 parser.add_argument('--include-drafts',action='store_true')
 parser.add_argument('--output',type=Path,default=P)
 parser.add_argument('--site-url',default='http://127.0.0.1:4173/staging')
 args=parser.parse_args();build(args.output,args.include_drafts,args.site_url)
