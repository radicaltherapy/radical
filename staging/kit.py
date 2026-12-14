"""Markdown-backed Survival Kit. Publication and video approval are explicit."""
from pathlib import Path
from html import escape as esc
import json, math, re
from datetime import date, datetime, timezone
from email.utils import format_datetime
from urllib.parse import urlparse
from xml.etree import ElementTree as ET
import markdown
from layout import render_page
P=Path(__file__).parent
CATEGORIES=['Local AI','Independent Cloud','Tools and Stacks','Team Practices','Field Notes']
def slugify(value): return re.sub(r'[^a-z0-9]+','-',value.lower()).strip('-')
def read_posts(content=P/'content/posts'):
 posts=[]
 for path in sorted(content.glob('*.md')):
  _,raw,body=path.read_text().split('---',2)
  m=json.loads(raw)
  if m['slug']!=slugify(m['slug']) or m['slug']!=path.stem:raise ValueError(f'Invalid slug in {path}')
  if m['status'] not in ['draft','published']:raise ValueError('Unknown status')
  if m['category'] not in CATEGORIES:raise ValueError('Unknown category')
  if m['status']=='published':
   if not m.get('approved_at') or not m.get('published'):raise ValueError('Published posts require approval and publication dates')
   date.fromisoformat(m['published']);date.fromisoformat(m['approved_at'])
   if re.search(r'\[(SOURCE NEEDED|CONFIRM WITH [^]]+)\]',body+' '+m['title']+' '+m['summary']):raise ValueError('Resolve editorial markers before publication')
   if m['how_to'] and not m.get('last_tested'):raise ValueError('How-to publication requires an actual test date')
  for field in ['buildly_url','open_build_url','transcript_url']:
   url=m['video'].get(field)
   if url and (urlparse(url).scheme!='https' or not urlparse(url).netloc):raise ValueError('Video links must be absolute HTTPS URLs')
  # Reading time includes code: an explicit rough estimate, not video duration.
  m.update(body=body.strip(),source=path,minutes=max(1,math.ceil(len(re.findall(r'\b\w+\b',body))/200)))
  posts.append(m)
 return sorted(posts,key=lambda x:x['chapter_order'])
def cards(posts,base):
 if not posts:return '<p class="empty-state">No published guides in this collection yet. The first guides are in editorial review.</p>'
 return '<div class="kit-posts">'+''.join(f'''<article class="kit-card"><div class="kit-card-meta"><span>{esc(p['category'])}</span><span>{'Draft for review' if p['status']=='draft' else esc(p['published'])}</span></div><h2><a href="{base}survival-kit/{p['slug']}/">{esc(p['title'])}</a></h2><p>{esc(p['summary'])}</p><p class="kit-card-foot">{p['minutes']} min read · Video {'planned' if p['video']['status']=='planned' else 'available'}</p></article>''' for p in posts)+'</div>'
def video_block(p):
 v=p['video'];published=v['status']=='published';out=f'<section class="video-version" id="video"><p class="eyebrow">Video version / {"Available" if published else "Planned"}</p><h2>{"Watch the walkthrough" if published else "A walkthrough belongs here."}</h2>'
 if published:
  links=[]
  for field,label in [('buildly_url','Watch on Buildly'),('open_build_url','Watch on Open Build'),('transcript_url','Read the transcript')]:
   if v.get(field):links.append(f'<a href="{esc(v[field],quote=True)}">{label}</a>')
  out+='<div class="media-links">'+''.join(links)+'</div>'
 else:
  out+='<p>No episode has been recorded or published for this draft. Planned for the Buildly and Open Build YouTube channels, with the written guide kept alongside it.</p><details><summary>Proposed video outline</summary><ol>'+''.join(f'<li>{esc(x)}</li>' for x in v['outline'])+'</ol></details><p class="small-note">Transcript and captions: pending recording. No player or third-party embed loads here.</p>'
 return out+'</section>'
def article(p,base):
 md=markdown.Markdown(extensions=['fenced_code','tables','toc'],extension_configs={'toc':{'toc_depth':'2-3','permalink':False}})
 body=md.convert(p['body'])
 # Contain wide code and tables; tabindex makes overflow areas keyboard-scrollable.
 body=body.replace('<pre>','<pre tabindex="0" aria-label="Code example">').replace('<table>','<div class="table-scroll" tabindex="0" role="region" aria-label="Comparison table"><table>').replace('</table>','</table></div>')
 tags=''.join(f'<a href="{base}survival-kit/tag/{slugify(t)}/">{esc(t)}</a>' for t in p['tags'])
 test=f'<p><strong>Last tested:</strong> {esc(p["last_tested"] or "Not yet tested")}. {esc(p.get("test_environment") or "Environment pending verification.")}</p>' if p['how_to'] else ''
 date_label='Draft updated' if p['status']=='draft' else 'Updated'
 status='<aside class="draft-note"><strong>Editorial draft — not published.</strong> Prepared for Gregory Lind’s review. Technical examples are not claimed as tested unless an actual test date is recorded.</aside>' if p['status']=='draft' else ''
 return f'''<article class="article-wrap wrap"><header class="article-header"><a class="text-link" href="{base}survival-kit/">Survival Kit</a><p class="eyebrow">{esc(p['category'])} / {esc(p['series'])}</p><h1>{esc(p['title'])}</h1><p class="article-deck">{esc(p['summary'])}</p><p class="article-meta">By {esc(p['author'])} · About {p['minutes']} min read · {date_label} <time datetime="{p['updated']}">{p['updated']}</time></p><div class="tag-list" aria-label="Tags">{tags}</div>{status}<div class="test-status">{test}<p>Source review: {p['sources_checked']}. Reading time is an estimate at 200 words/minute, including code.</p></div><div class="media-links"><a href="#video">Video version</a><a href="draft.md" download>Download Markdown</a></div></header><div class="article-layout"><aside class="article-toc"><p class="eyebrow">In this guide</p>{md.toc}</aside><div><div class="prose">{body}</div>{video_block(p)}<aside class="author-bio"><p class="eyebrow">About the author</p><h2>Gregory Lind</h2><p>Gregory Lind leads Radical Therapy for Developers, connecting transparent team practices with local automation and practical assistance. This draft is prepared for his editorial review.</p><p>Disclosure: Gregory Lind is involved in Buildly, CollabHub Forge, and ProductLabs.app.</p></aside><a class="text-link" href="{base}survival-kit/">Explore the rest of the Survival Kit</a></div></div></article>'''
def build_kit(output,include_drafts=False,site_url='http://127.0.0.1:4173/staging',content=P/'content/posts'):
 posts=read_posts(content);visible=[p for p in posts if include_drafts or p['status']=='published'];published=[p for p in posts if p['status']=='published']
 output=Path(output);generated=[]
 def write(path,text):
  f=output/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(text);generated.append(path)
 def page(path,title,body,base):write(path,render_page(title,body,base,'survival-kit'))
 base='../'
 categorylinks=''.join(f'<a href="category/{slugify(c)}/">{esc(c)}</a>' for c in CATEGORIES)
 note='<p class="draft-note">Local editorial review: unpublished drafts are excluded from RSS and the default build.</p>' if include_drafts else ''
 hub=f'''<section class="kit-hero wrap"><p class="eyebrow">How to Survive the AI Apocalypse</p><h1>The Survival Kit</h1><p class="article-deck">Useful automation, one task at a time. Written guides, working notes, and planned video walkthroughs for tools you can understand and control.</p><p class="kit-promise">Start with the job. Use a script where it fits. Add local model assistance where it helps. Keep a human review step.</p>{note}<nav class="category-nav" aria-label="Guide categories">{categorylinks}</nav></section><section class="wrap kit-collection"><div class="section-title"><h2>{"Launch drafts" if include_drafts else "Latest guides"}</h2><a href="feed.xml">RSS · published posts only</a></div>{cards(visible,base)}</section><section class="wrap section"><div class="media-grid kit-media"><article><p class="eyebrow">Read it. Watch it. Try it.</p><h2>Same task.<br>Another way in.</h2><p>Each guide includes space for a video demonstration, transcript, and captions. Episodes are planned for both the Open Build and Buildly YouTube channels.</p><div class="media-links"><a href="https://www.youtube.com/@buildlyio">Buildly on YouTube</a><a href="https://www.open.build/">Open Build</a></div><p class="small-note">[CONFIRM WITH GREGORY LIND] Open Build’s direct channel URL. No episodes published for these drafts.</p></article><article><p class="eyebrow">People behind the tools</p><h2>Keep the conversation practical.</h2><p>Find collaborators through <a href="https://collab.buildly.io/">CollabHub</a>, and visit <a href="https://firstcityfoundry.com/">Stone &amp; Spark</a> for our podcast. Relevant episodes will be connected to the guides as they become available.</p><p class="small-note">[CONFIRM WITH GREGORY LIND] Direct podcast and episode URLs. Gregory Lind is involved in Buildly, CollabHub Forge and ProductLabs.app.</p></article></div></section>'''
 page('survival-kit/index.html','Survival Kit — local automation and practical assistance',hub,base)
 for p in visible:
  path='survival-kit/'+p['slug']+'/'
  page(path+'index.html',p['title'],article(p,'../../'),'../../')
  if include_drafts: write(path+'draft.md',p['source'].read_text())
 for typ,values in [('category',CATEGORIES),('tag',sorted({t for p in visible for t in p['tags']}))]:
  for value in values:
   found=[p for p in visible if (p['category']==value if typ=='category' else value in p['tags'])]
   body=f'<section class="wrap section"><a class="text-link" href="../../../survival-kit/">All Survival Kit guides</a><p class="eyebrow">{typ.title()}</p><h1 class="collection-title">{esc(value)}</h1>'+cards(found,'../../../')+'</section>'
   page(f'survival-kit/{typ}/{slugify(value)}/index.html',value+' | Survival Kit',body,'../../../')
 # Only approved published entries enter the feed, even during draft review.
 rss=ET.Element('rss',version='2.0');channel=ET.SubElement(rss,'channel')
 for tag,value in [('title','Radical Therapy — Survival Kit'),('link',site_url.rstrip('/')+'/survival-kit/'),('description','Local task-driven automation and practical assistance. Published guides only.'),('language','en')]:ET.SubElement(channel,tag).text=value
 for p in sorted(published,key=lambda p:p['published'],reverse=True):
  item=ET.SubElement(channel,'item');url=site_url.rstrip('/')+'/survival-kit/'+p['slug']+'/'
  for tag,value in [('title',p['title']),('link',url),('guid',url),('description',p['summary']),('pubDate',format_datetime(datetime.fromisoformat(p['published']).replace(tzinfo=timezone.utc)))]:ET.SubElement(item,tag).text=value
 write('survival-kit/feed.xml','<?xml version="1.0" encoding="utf-8"?>\n'+ET.tostring(rss,encoding='unicode'))
 manifest=output/'survival-kit/.generated.json'
 previous=json.loads(manifest.read_text()) if manifest.exists() else []
 # Remove only stale generated output, never Markdown source or untracked content.
 for rel in set(previous)-set(generated):
  f=output/rel
  if rel.startswith('survival-kit/') and '..' not in Path(rel).parts and f.is_file() and not f.is_symlink():f.unlink()
 write('survival-kit/.generated.json',json.dumps(generated,indent=2))
 return visible
