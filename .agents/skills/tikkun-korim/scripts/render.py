import json
import re
import sys

import uharfbuzz as hb
from pathlib import Path
from fontTools.ttLib import TTFont
data=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
pdf=sys.argv[2]
plain=lambda s:' '.join(re.sub('[^א-ת ]','',s.replace('־',' ')).split())
font=str(Path(__file__).resolve().parents[1]/'assets/ShlomoStam.ttf')
from reportlab.pdfgen.canvas import Canvas
from fontTools.pens.basePen import BasePen
c=Canvas(pdf,pagesize=(792,612))
c.setTitle(data['title'])
class Pen(BasePen):
 def _moveTo(self,p):self.path.moveTo(*p)
 def _lineTo(self,p):self.path.lineTo(*p)
 def _curveToOne(self,*pts):self.path.curveTo(*(v for p in pts for v in p))
 def _closePath(self):self.path.close()
from collections import Counter
from fontTools.pens.boundsPen import BoundsPen
counts=Counter()
def emphasis(name):
 # Center enlargement on the existing vowel and anchor at its top edge.
 mid,top,low=(123.5,-194,-749) if name=='sheva' else (224.5,-154,-825)
 wx,wy=(1.78,1.48) if name=='sheva' else (1.67,1.38)
 c.setFillGray(0);c.setStrokeGray(0)
 bottom=top+(low-top)*wy
 c.translate(mid,top);c.scale(wx,wy);c.translate(-mid,-top)
class Font:
 def __init__(self,file):
  self.t=TTFont(file);self.g=self.t.getGlyphSet()
  self.f = hb.Font(hb.Face(Path(file).read_bytes()))
  self.u = self.t['head'].unitsPerEm
  self.f.scale = (self.u, self.u)

 def shape(self, text):
  buffer = hb.Buffer()
  buffer.add_str(text)
  buffer.guess_segment_properties()
  hb.shape(self.f, buffer)
  glyphs = []
  advance = 0
  for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
   if info.codepoint == 0:
    raise ValueError(f"Missing glyph in {text!r}")
   name = self.t.getGlyphName(info.codepoint)
   glyphs.append((name, advance + position.x_offset, position.y_offset))
   advance += position.x_advance
  return glyphs, advance

 def line(self,s,x,y,pt,width=None,marks=""):
  assert len(marks)==s.count("ְ") and set(marks)<=set("an")
  words=[self.shape(w) for w in s.split()[::-1]];sc=pt/self.u
  length=sum(w*sc for a,w in words);n=len(words)-1
  gap=pt*.29
  if width and n:
   gap=max(pt*.22,min(pt*.48,gap+.65*((width-length)/n-gap)))
  elif width is None:width=length+n*gap
  if not length: return
  if not n: width=min(width,length*1.15)
  sx=(width-gap*n)/length*sc
  x-=width
  for (a,w),token in zip(words,s.split()[::-1]):
   k=token.count("ְ")
   flags=[v=="a" for v in marks[len(marks)-k:]]
   marks=marks[:len(marks)-k]
   if 'יהוה' in plain(token):
    pos=0
    for part in token.split('־'):
     end=pos+part.count('ְ')
     if 'יהוה' in plain(part): flags[pos:end]=[None]*(end-pos)
     pos=end
   assert len(flags)==sum('sheva' in name for name,_,_ in a)
   assert sum(('qamats' in name and name != 'hatafqamats') for name,_,_ in a)==token.count('ָ')+token.count('ׇ')
   for name,dx,dy in a:
    c.saveState();c.translate(x+dx*sx,y+dy*sc);c.scale(sx,sc)
    color=None
    if 'sheva' in name:
     active=flags.pop()
     counts['unmarked' if active is None else 'na' if active else 'nach']+=1
     if active:color=True
    if ('qamats' in name and name != 'hatafqamats'):
     counts['katan' if name=='qamatsqatan' else 'gadol']+=1
     if name=='qamatsqatan':color=True
    if color and plain(token)=='יסקלנו': c.translate(176,-75)
    if color:emphasis(name)
    pen=Pen(self.g);pen.path=c.beginPath();self.g[name].draw(pen);c.drawPath(pen.path,fill=1,stroke=0,fillMode=1);c.restoreState()
   x+=w*sx+gap
l=Font(font)
pointed=Font(str(Path(font).with_name('ShlomoSemiStam.ttf')))
for page in data['pages']:
 rows=page['rows']
 assert 1<=len(rows)<=18
 step=min(36,493/max(1,len(rows)-1))
 size=17.5 if step>=34 else 16.4
 top=533 if step>=34 else 540
 foot=max(30,top-(len(rows)-1)*step-33)
 c.setFillGray(0)
 title='Tikkun Korim  ·  '+data['title']
 c.setFont('Helvetica-Bold',min(14,235*14/c.stringWidth(title,'Helvetica-Bold',14)))
 c.drawString(27,584,title)
 pointed.line(data['heading'],765,584,19)
 c.setStrokeGray(.2);c.setLineWidth(1);c.line(27,570,765,570)
 c.setLineWidth(.55);c.setStrokeGray(.56);c.line(396,560,396,foot+10);c.line(27,foot,765,foot)
 c.setFont('Helvetica',8);c.drawString(27,foot-14,data['credit']);c.drawRightString(765,foot-14,page['layout'])
 for i,row in enumerate(rows):
  for part in (row if isinstance(row,list) else [row]):
   b=part['text']
   a=part.get('scroll',plain(b))
   assert a==plain(a)
   start=part.get('start',0)
   width=part.get('width',1-start)
   assert 0<=start<start+width<=1.00001
   y=top-i*step
   l.line(a,380-353*start,y,size,width*353)
   pointed.line(b,765-353*start,y,size,width*353,part.get('shva',''))
 for x,label,name,bold in [(276,'Shva na','sheva',True),(349,'Shva nach','sheva',False),(440,'Kamatz katan','qamatsqatan',True),(550,'Kamatz gadol','qamats',False)]:
  c.setFillGray(0);c.setFont('Helvetica-Bold' if bold else 'Helvetica',10)
  c.drawString(x+10,586,label)
  c.saveState();c.translate(x,594);c.scale(.009,.009)
  c.translate(-123.5 if name=='sheva' else -224.5,0)
  if bold:emphasis(name)
  pen=Pen(l.g);pen.path=c.beginPath();l.g[name].draw(pen);c.drawPath(pen.path,fill=1,stroke=0,fillMode=1);c.restoreState()
 c.showPage()
c.save()
print(counts)
