from pathlib import Path
import json, html
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.varLib.instancer import instantiateVariableFont
import cairosvg
P=Path(__file__).parent
sans=instantiateVariableFont(TTFont(P/'fonts/IBMPlexSans[wdth,wght].ttf'),{'wght':600,'wdth':100},inplace=False)
regular=instantiateVariableFont(TTFont(P/'fonts/IBMPlexSans[wdth,wght].ttf'),{'wght':400,'wdth':100},inplace=False)
mono=TTFont(P/'fonts/IBMPlexMono-Regular.ttf')
def text(s,x,y,size=20,color='#172923',font=sans):
 gs=font.getGlyphSet(); cm=font.getBestCmap(); scale=size/font['head'].unitsPerEm; out=[];cursor=0
 for c in s:
  n=cm.get(ord(c),'.notdef'); pen=SVGPathPen(gs); gs[n].draw(pen)
  out.append(f'<path transform="translate({cursor} 0)" d="{pen.getCommands()}"/>');cursor+=gs[n].width
 return f'<g aria-label="{html.escape(s)}" fill="{color}" transform="translate({x} {y}) scale({scale} {-scale})">'+''.join(out)+'</g>'
def svg(body,w,h,title):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{html.escape(title)}</title>{body}</svg>'
marks={
 '01-local-prompt':'<rect x="5" y="9" width="54" height="42" rx="7"/><path d="m16 21 10 9-10 9m18 0h13M25 58h14"/>',
 '02-code-couch':'<path d="m12 12-7 7v10l-3 3 3 3v10l7 7m40-40 7 7v10l3 3-3 3v10l-7 7M17 33V22q0-5 5-5h20q5 0 5 5v11M15 30v15h34V30M16 35h32M21 45v7m22-7v7"/>',
 '03-survival-signal':'<circle cx="32" cy="32" r="26"/><circle cx="32" cy="32" r="13"/><path d="m14 14 9 9m18 18 9 9M14 50l9-9m18-18 9-9"/>'}
def mark(k,x=0,y=0,size=64,color='#172923'):
 return f'<g transform="translate({x} {y}) scale({size/64})" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{marks[k]}</g>'
names=['Local prompt','Code couch','Survival signal']
reasons=['Your machine. Your judgment. A prompt with a place to live.','A human pause inside code. The strongest link to Radical Therapy.','Practical preparedness. A clear badge for the blog and starter kit.']
for k in marks:
 for mode,c in [('ink','#172923'),('reverse','#F6F3EB')]:
  body=mark(k,0,4,72,c)+text('Radical Therapy',92,39,36,c)+text('FOR DEVELOPERS',94,66,14,c,mono)
  (P/'logos'/f'{k}-{mode}.svg').write_text(svg(body,440,84,'Radical Therapy for Developers — '+k))
  (P/'logos'/f'{k}-mark-{mode}.svg').write_text(svg(mark(k,color=c),64,64,k+' mark'))
  fav=svg(mark(k,size=32,color=c),32,32,k+' favicon')
  (P/'logos'/f'{k}-favicon-{mode}.svg').write_text(fav)
  cairosvg.svg2png(bytestring=fav.encode(),write_to=str(P/'logos'/f'{k}-favicon-{mode}.png'))
# Presentation board: vector text throughout, independent of installed fonts.
b='<rect width="1440" height="1410" fill="#F6F3EB"/>'
b+=text('RADICAL THERAPY / IDENTITY STUDY',64,57,15,font=mono)
b+=text('Use AI. Keep your independence.',64,119,48)
b+=text('Three directions for a practical, human-centered developer brand.',66,159,21,font=regular)
for i,(k,name,reason) in enumerate(zip(marks,names,reasons)):
 y=204+i*342
 b+=f'<rect x="40" y="{y}" width="1360" height="318" rx="16" fill="#FFFFFF"/>'
 b+=text(f'0{i+1} / {name.upper()}',64,y+39,16,font=mono)
 b+=text(reason,64,y+73,19,font=regular)
 b+=mark(k,74,y+119,90)+text('Radical Therapy',190,y+157,43)+text('FOR DEVELOPERS',193,y+188,16,font=mono)
 b+=f'<rect x="730" y="{y+100}" width="638" height="136" rx="10" fill="#172923"/>'
 b+=mark(k,754,y+124,80,'#F6F3EB')+text('Radical Therapy',854,y+158,37,'#F6F3EB')+text('FOR DEVELOPERS',856,y+187,14,'#F6F3EB',mono)
 b+=text('32 PX',76,y+281,13,font=mono)+mark(k,150,y+258,32)
 b+=f'<rect x="205" y="{y+253}" width="42" height="42" rx="6" fill="#172923"/>'+mark(k,210,y+258,32,'#F6F3EB')
 b+=text(['Local-first / tooling / developer control','Human-centered / memorable / recommended','Editorial / field guide / survival kit'][i],292,y+281,17,font=regular)
b+=text('ONE BRAND. A CALMER KIND OF REBELLION.',64,1284,16,font=mono)
b+=text('Pro-AI. Anti-dependency. No mushroom clouds required.',64,1323,25)
b+=text('Review only · December 2026 · Original marks · No site-wide changes',64,1370,15,font=regular)
(P/'logo-directions.svg').write_text(svg(b,1440,1410,'Three Radical Therapy logo directions'))
cairosvg.svg2png(bytestring=svg(b,1440,1410,'Logo directions').encode(),write_to=str(P/'logo-directions.png'))
colors={'Ink':'#172923','Paper':'#F6F3EB','White':'#FFFFFF','Forest':'#24634B','Rust':'#A43E26','Muted':'#526159','Mint':'#C8E7D4'}
def lum(h):
 vals=[int(h[i:i+2],16)/255 for i in (1,3,5)]; vals=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals]
 return sum(a*b for a,b in zip(vals,[.2126,.7152,.0722]))
pairs=[('Ink','Paper'),('Muted','Paper'),('Forest','Paper'),('Rust','Paper'),('White','Forest'),('White','Rust'),('Paper','Ink'),('Mint','Ink')]
ratios=[]
for a,c in pairs:
 l1,l2=sorted([lum(colors[a]),lum(colors[c])]);ratios.append((a,c,round((l2+.05)/(l1+.05),2)))
(P/'contrast.json').write_text(json.dumps({'method':'WCAG sRGB relative luminance; solid colors, no opacity','pairs':[{'foreground':a,'background':c,'ratio':v,'AA_normal_text':v>=4.5} for a,c,v in ratios]},indent=2))
# One-page brand reference, 1200 x 1560.
g='<rect width="1200" height="1560" fill="#F6F3EB"/>'+text('RADICAL THERAPY FOR DEVELOPERS',54,60,15,font=mono)+text('Brand field guide',54,122,49)+text('Direction pending selection / v0.1 / December 2026',56,158,17,font=regular)
def line(s,y,size=19,font=regular):return text(s,56,y,size,font=font)
g+=line('01  POSITION',218,16,mono)+line('Use AI. Keep your independence.',263,34,sans)+line('Keep your skills, your data, and your sanity. Practical survival, not doom.',298)
g+=line('Blog: How to Survive the AI Apocalypse',331,21,sans)
g+=line('02  PALETTE',392,16,mono)
for i,(n,c) in enumerate(colors.items()):
 xx=56+i*158; g+=f'<rect x="{xx}" y="418" width="138" height="70" rx="6" fill="{c}" stroke="#526159"/>'+text(n,xx,514,17)+text(c,xx,539,13,font=mono)
g+=line('Approved text pairs (AA normal text ≥ 4.5:1):',585,19,sans)
for i,(a,c,v) in enumerate(ratios):g+=text(f'{a} / {c}  {v}:1',56+(i%2)*550,621+(i//2)*30,16,font=mono)
g+=line('03  TYPE',770,16,mono)+line('IBM Plex Sans — clear, warm, editorial.',812,29,sans)+line('400 body · 600 headings · body 18px / 1.6 · text measure 65ch',846)
g+=line('IBM Plex Mono — code, labels, metadata.',886,23,mono)+line('400 code · 14–16px metadata · self-host originals; retain OFL licenses.',920)
g+=line('04  MARK & GRAPHICS',979,16,mono)+line('One-color mark + wordmark. Use Ink on light; Paper on dark.',1017)+line('Clear space: half the mark width. Minimum lockup: 240px; mark: 32px.',1049)+line('Use the mark alone for favicons. Never squeeze, tilt, shadow or add gradients.',1081)+line('Graphics: useful diagrams, real interfaces, original line art. No disaster imagery.',1113)
g+=line('05  VOICE & INTERFACE',1173,16,mono)+line('Dry, honest, useful. Make the point before making the joke.',1211)+line('“Your laptop is not a data center. That can be a feature.”',1243,21,sans)+line('Calm layouts; visible focus; underlined links; 44px targets; reduced motion.',1277)+line('Use color plus labels for status. Test keyboard, zoom and mobile layouts.',1309)
g+=line('06  EDITORIAL RULE',1366,16,mono)+line('Show sources, tradeoffs, author, reading time and actual last-tested dates.',1404)+line('Disclose partner involvement. Never invent results, endorsements or urgency.',1436)
g+=line('Original logo geometry. IBM Plex fonts: SIL OFL 1.1; licenses bundled locally.',1503,15)
(P/'brand-guide.svg').write_text(svg(g,1200,1560,'One-page Radical Therapy brand guide'))
cairosvg.svg2png(bytestring=svg(g,1200,1560,'Brand guide').encode(),write_to=str(P/'brand-guide.png'))
print(ratios)
