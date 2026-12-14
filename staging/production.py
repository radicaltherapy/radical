"""Package only public pages. Draft sources and the local editor never enter output."""
from pathlib import Path
import argparse,re,shutil
from html import escape
from build import build
P=Path(__file__).resolve().parent

from seo import optimize, SITE
def package(output, content=P/'content/posts'):
 output=Path(output).resolve()
 if output.exists() and any(output.iterdir()):raise ValueError('Use an empty production output directory')
 posts=build(output,include_drafts=False,site_url=SITE,content=content)
 shutil.copytree(P.parent/'assets',output/'assets',dirs_exist_ok=True,ignore=shutil.ignore_patterns('.DS_Store','*.scss','Readme.txt'))
 shutil.copytree(P/'assets',output/'assets',dirs_exist_ok=True)
 for name in ['CNAME','presentation.html']:shutil.copy2(P.parent/name,output/name)
 for page in output.rglob('*.html'):
  s=page.read_text()
  s=s.replace('<meta name="robots" content="noindex,nofollow">','')
  s=re.sub(r'<div class="review">.*?</div>','',s)
  s=s.replace('Local staging review of Radical Therapy for Developers:','Radical Therapy for Developers:')
  s=s.replace('Local preview · No analytics or email collection.<br>','')
  s=re.sub(r'<span class="pending">.*?</span>','',s)
  s=re.sub(r'<p class="small-note">\[CONFIRM WITH GREGORY LIND\].*?</p>','',s)
  s=s.replace('The two-week format comes from the earlier website; adapt it to the team rather than asking the team to fit the template.','Adapt the two-week format to the team rather than asking the team to fit the template.')
  s=s.replace('Newsletter signup will open after the provider and privacy details are approved.','Newsletter signup is coming soon.')
  s=s.replace('Preview only · No email addresses collected','Coming soon · No email addresses collected')
  s=s.replace('You can try the written walkthrough before a video is recorded.','Written walkthroughs and videos are in development.')
  s=s.replace('The first guides are in editorial review.','The first guides are coming soon.')
  s=s.replace('href="./../book.html"','href="book.html"').replace('src="./../assets/','src="assets/')
  s=s.replace('href="index.html#features"','href="teams/"').replace('href="index.html#partners"','href="teams/#partners"')
  s=s.replace('https://radicaltherapy.github.io/radical/book.html','https://www.radicaltherapy.dev/book.html')
  s=s.replace('href="https://www.radicaltherapy.dev/book"','href="https://www.radicaltherapy.dev/book.html"')
  s=s.replace('<a href="draft.md" download>Download Markdown</a>','').replace(' This draft is prepared for his editorial review.','').replace('for this draft','for this guide')
  page.write_text(s)
 redirects={'articles.html':'survival-kit/','starter-kit.html':'survival-kit/','assessment.html':'teams/','branch.html':'teams/','primer.html':'teams/','rad-process-guide.html':'teams/','gpt-access.html':'survival-kit/','buildly-intro.html':'teams/#partners','portfolio-details.html':'teams/','book/index.html':'../book.html'}
 for old,destination in redirects.items():
  p=output/old;p.parent.mkdir(parents=True,exist_ok=True)
  p.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Radical Therapy</title><meta http-equiv="refresh" content="0; url={escape(destination)}"><link rel="canonical" href="https://www.radicaltherapy.dev/{destination}"><p>This page has moved. <a href="{escape(destination)}">Continue to Radical Therapy</a>.</p></html>')
 (output/'survival-kit/.generated.json').unlink(missing_ok=True)
 (output/'.nojekyll').touch()
 optimize(output,posts)
 print('Production package ready; no drafts, admin, or review notes included.')
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('output',type=Path);package(parser.parse_args().output)
