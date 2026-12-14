import json, re
from html import escape, unescape
from urllib.parse import urljoin
from xml.etree import ElementTree as ET

SITE = 'https://radicaltherapy.dev/'
PAGES = {
    '': ('Local AI and Open-Source Tools | Radical Therapy for Developers',
         'Explore local AI on Linux, open-weight models and independent cloud options with Gregory Lind. Keep your tools portable and your team in control.'),
    'teams/': ('Transparent Software Teams and Local AI | Radical Therapy',
               'Try a two-week plan for software teams. Include AI tasks in estimates, share handoffs and give people time for code review and mentoring.'),
    'book.html': ('Radical Therapy for Software Development Teams | Gregory Lind and Maryna Mishchenko',
                  'Explore the 2024 Apress book by Gregory Lind and Maryna Mishchenko on remote teams, trust and positive motivation. Join the updated-edition waitlist.'),
    'survival-kit/': ('How to Survive the AI Apocalypse | Survival Kit',
                      'Follow Gregory Lind’s Survival Kit for practical guides on local AI, Linux, independent cloud hosting and transparent software development.'),
    'presentation.html': ('Radical Therapy in the AI Age | Buildly presentation',
                          'Explore the Buildly presentation on AI-assisted software development and team practices.')
}

def optimize(root, posts):
    analytics = re.search(r'<script data-forgeweb-analytics>.*?</script>', (root/'presentation.html').read_text(), re.S)[0]
    sitemap = ET.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    author = {'@type':'Person','name':'Gregory Lind','@id':SITE+'#gregory-lind'}
    articles = {'survival-kit/'+p['slug']+'/':p for p in posts}
    for file in sorted(root.rglob('*.html')):
        path = file.relative_to(root).as_posix().removesuffix('index.html')
        url = SITE + path
        html = file.read_text()
        if 'http-equiv="refresh"' in html:
            dest = re.search(r'url=([^"]+)',html,re.I)[1]
            canonical = urljoin(url, dest).split('#')[0]
            html = re.sub('<link rel="canonical"[^>]*>', '',html)
            file.write_text(html.replace('<title>',f'<link rel="canonical" href="{canonical}"><title>',1))
            continue
        title, desc = PAGES.get(path, ('',''))
        obj = {'@type':'WebPage'}
        if path == '':
            obj = {'@type':'WebSite','creator':author}
        elif path == 'book.html':
            obj = {'@type':'Book','name':'Radical Therapy for Software Development Teams','author':[author,{'@type':'Person','name':'Maryna Mishchenko'}],'datePublished':'2024','publisher':{'@type':'Organization','name':'Apress'},'sameAs':'https://link.springer.com/book/10.1007/979-8-8688-0187-7'}
        elif path in articles:
            post = articles[path]
            title,desc = post['title']+' | Survival Kit',post['summary']
            obj = {'@type':'BlogPosting','headline':post['title'],'author':author,'datePublished':post['published'],'dateModified':post['updated']}
        elif path.startswith('survival-kit/'):
            obj = {'@type':'CollectionPage'}
            if not title:
                title = unescape(re.search('<title>(.*?)</title>',html)[1])
                desc = 'Explore Survival Kit guides about '+title.split(' |')[0]+' by Gregory Lind.'
        if not title: raise ValueError(path)
        image = SITE+'assets/social.png'
        obj.update({'@context':'https://schema.org','url':url,'description':desc,'image':image})
        obj.setdefault('name',title)
        tags = [f'<title>{escape(title)}</title>',f'<link rel="canonical" href="{url}">',
                f'<meta name="description" content="{escape(desc)}">',
                '<meta name="twitter:card" content="summary_large_image">',
                '<script type="application/ld+json">'+json.dumps(obj).replace('<',r'\u003c')+'</script>']
        for k,v in {'title':title,'description':desc,'image':image,'url':url,'type':'article' if path in articles else 'website'}.items():
            tags.append(f'<meta property="og:{k}" content="{escape(v)}">')
        if ('/category/' in path or '/tag/' in path) and 'class="empty-state"' in html:
            tags.append('<meta name="robots" content="noindex,follow">')
        else:
            ET.SubElement(ET.SubElement(sitemap,'url'),'loc').text=url
        if 'data-forgeweb-analytics' not in html: tags.append(analytics)
        html = re.sub(r'<title>.*?</title>|<meta name="description"[^>]*>', '', html, flags=re.S)
        file.write_text(html.replace('</head>', '\n'.join(tags)+'\n</head>',1))
    ET.ElementTree(sitemap).write(root/'sitemap.xml',encoding='utf-8',xml_declaration=True)
    (root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+SITE+'sitemap.xml\n')
