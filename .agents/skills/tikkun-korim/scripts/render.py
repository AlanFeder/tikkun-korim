import argparse
import json
import re

import uharfbuzz as hb
from pathlib import Path
from fontTools.ttLib import TTFont
parser=argparse.ArgumentParser(description='Render a Tikkun Korim PDF from prepared JSON.')
parser.add_argument('input',help='Path to input UTF-8 JSON file')
parser.add_argument('output',help='Path to output PDF file')
parser.add_argument('--orientation',choices=('portrait','landscape'),default=None,help='Page orientation (overrides JSON orientation; defaults to portrait)')
args=parser.parse_args()
data=json.loads(Path(args.input).read_text(encoding='utf-8'))
orientation=args.orientation or data.get('orientation','portrait')
if orientation not in ('portrait','landscape'):
 raise ValueError(f"Unsupported orientation {orientation!r}; expected 'portrait' or 'landscape'")
pdf=args.output
plain=lambda s:' '.join(re.sub('[^א-ת ]','',s.replace('־',' ')).split())
font=str(Path(__file__).resolve().parents[1]/'assets/ShlomoStam.ttf')
from reportlab.pdfgen.canvas import Canvas
from fontTools.pens.basePen import BasePen
pagesize=(612,792) if orientation=='portrait' else (792,612)
c=Canvas(pdf,pagesize=pagesize)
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
if orientation=='portrait':
 margin,right_x,mid_x,col_w,left_col_x=24,588,306,270,294
 max_rows,max_step,span_h,step_cut,size_lg,size_sm,top_lg,top_sm,foot_min,foot_pad=28,28,639,25,13.4,12.6,695,700,32,24
 title_y,title_pt,title_max_w,heading_pt=758,13.5,360,17.5
 hdr_rule_y,div_top_y,div_bot_pad,foot_text_dy,foot_pt=724,715,8,13,7.5
 key_items=[(134,'Shva na','sheva',True),(214,'Shva nach','sheva',False),(304,'Kamatz katan','qamatsqatan',True),(410,'Kamatz gadol','qamats',False)]
 key_font_pt,key_label_y,key_sym_y,key_sym_dx,key_scale=9.5,736,743.5,9,.0085
else:
 margin,right_x,mid_x,col_w,left_col_x=27,765,396,353,380
 max_rows,max_step,span_h,step_cut,size_lg,size_sm,top_lg,top_sm,foot_min,foot_pad=18,36,493,34,17.5,16.4,533,540,30,33
 title_y,title_pt,title_max_w,heading_pt=584,14,235,19
 hdr_rule_y,div_top_y,div_bot_pad,foot_text_dy,foot_pt=570,560,10,14,8
 key_items=[(276,'Shva na','sheva',True),(349,'Shva nach','sheva',False),(440,'Kamatz katan','qamatsqatan',True),(550,'Kamatz gadol','qamats',False)]
 key_font_pt,key_label_y,key_sym_y,key_sym_dx,key_scale=10,586,594,10,.009
for page in data['pages']:
 rows=page['rows']
 assert 1<=len(rows)<=max_rows
 step=min(max_step,span_h/max(1,len(rows)-1))
 size=size_lg if step>=step_cut else size_sm
 top=top_lg if step>=step_cut else top_sm
 foot=max(foot_min,top-(len(rows)-1)*step-foot_pad)
 c.setFillGray(0)
 title='Tikkun Korim  ·  '+data['title']
 c.setFont('Helvetica-Bold',min(title_pt,title_max_w*title_pt/c.stringWidth(title,'Helvetica-Bold',title_pt)))
 c.drawString(margin,title_y,title)
 pointed.line(data['heading'],right_x,title_y,heading_pt)
 c.setStrokeGray(.2);c.setLineWidth(1);c.line(margin,hdr_rule_y,right_x,hdr_rule_y)
 c.setLineWidth(.55);c.setStrokeGray(.56);c.line(mid_x,div_top_y,mid_x,foot+div_bot_pad);c.line(margin,foot,right_x,foot)
 foot_w=c.stringWidth(data['credit'],'Helvetica',foot_pt)+c.stringWidth(page['layout'],'Helvetica',foot_pt)
 foot_avail=right_x-margin-16
 actual_foot_pt=foot_pt if foot_w<=foot_avail else foot_pt*foot_avail/foot_w
 c.setFont('Helvetica',actual_foot_pt);c.drawString(margin,foot-foot_text_dy,data['credit']);c.drawRightString(right_x,foot-foot_text_dy,page['layout'])
 for i,row in enumerate(rows):
  for part in (row if isinstance(row,list) else [row]):
   b=part['text']
   a=part.get('scroll',plain(b))
   assert a==plain(a)
   start=part.get('start',0)
   width=part.get('width',1-start)
   assert 0<=start<start+width<=1.00001
   y=top-i*step
   l.line(a,left_col_x-col_w*start,y,size,width*col_w)
   pointed.line(b,right_x-col_w*start,y,size,width*col_w,part.get('shva',''))
 for x,label,name,bold in key_items:
  c.setFillGray(0);c.setFont('Helvetica-Bold' if bold else 'Helvetica',key_font_pt)
  c.drawString(x+key_sym_dx,key_label_y,label)
  c.saveState();c.translate(x,key_sym_y);c.scale(key_scale,key_scale)
  c.translate(-123.5 if name=='sheva' else -224.5,0)
  if bold:emphasis(name)
  pen=Pen(l.g);pen.path=c.beginPath();l.g[name].draw(pen);c.drawPath(pen.path,fill=1,stroke=0,fillMode=1);c.restoreState()
 c.showPage()
c.save()
print(counts)
