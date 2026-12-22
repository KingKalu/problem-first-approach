from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Preformatted,HRFlowable,Table,TableStyle
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'pdfs';OUT.mkdir(exist_ok=True)
for n,p in [('DV','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),('DVB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),('DVM','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')]:pdfmetrics.registerFont(TTFont(n,p))
ink=colors.HexColor('#17324D');teal=colors.HexColor('#087E83');mid=colors.HexColor('#597083');ss=getSampleStyleSheet()
for name,kw in [('T',dict(fontName='DVB',fontSize=25,leading=31,textColor=ink,spaceAfter=12)),('H',dict(fontName='DVB',fontSize=16,leading=21,textColor=ink,spaceBefore=11,spaceAfter=6,keepWithNext=True)),('S',dict(fontName='DVB',fontSize=11,leading=15,textColor=teal,spaceBefore=8,spaceAfter=4,keepWithNext=True)),('B',dict(fontName='DV',fontSize=8.8,leading=13,textColor=ink,spaceAfter=5)),('L',dict(fontName='DV',fontSize=8.5,leading=12,leftIndent=12,firstLineIndent=-8,textColor=ink,spaceAfter=3)),('C',dict(fontName='DVM',fontSize=7.2,leading=10,textColor=colors.HexColor('#ECF4F6'),backColor=colors.HexColor('#172633'),borderPadding=8,leftIndent=5,rightIndent=5,spaceBefore=4,spaceAfter=8)),('Q',dict(fontName='DVB',fontSize=9,leading=13,textColor=ink,backColor=colors.HexColor('#EAF4F3'),borderColor=teal,borderWidth=.6,borderPadding=8,spaceBefore=5,spaceAfter=8)),('Cell',dict(fontName='DV',fontSize=7,leading=9.3,textColor=ink)),('HC',dict(fontName='DVB',fontSize=7,leading=9.3,textColor=colors.white))]:ss.add(ParagraphStyle(name=name,**kw))
def inline(s):
 import re
 return ''.join('<b>'+escape(x[2:-2])+'</b>' if x.startswith('**') and x.endswith('**') else escape(x) for x in re.split(r'(\*\*.*?\*\*)',s))
def parse(text):
 out=[];ls=text.splitlines();i=0;code=False;buf=[]
 while i<len(ls):
  x=ls[i].rstrip()
  if x.startswith('```'):
   if code:out.append(Preformatted('\n'.join(buf),ss['C'],maxLineLength=100));buf=[];code=False
   else:code=True
   i+=1;continue
  if code:buf.append(x);i+=1;continue
  if not x:out.append(Spacer(1,3));i+=1;continue
  if x=='---':out.append(HRFlowable(width='100%',thickness=2,color=teal,spaceBefore=5,spaceAfter=8));i+=1;continue
  if x.startswith('|'):
   rows=[]
   while i<len(ls) and ls[i].strip().startswith('|'):
    r=[v.strip() for v in ls[i].strip().strip('|').split('|')]
    if not all(set(v)<=set('-: ') for v in r):rows.append(r)
    i+=1
   if rows:
    n=max(map(len,rows));rows=[r+['']*(n-len(r)) for r in rows];data=[[Paragraph(escape(v),ss['HC'] if ri==0 else ss['Cell']) for v in r] for ri,r in enumerate(rows)];w=(A4[0]-36*mm)/n;t=Table(data,colWidths=[w]*n,repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),ink),('GRID',(0,0),(-1,-1),.3,colors.HexColor('#CFD9E0')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F3F6F8')])]));out.extend([t,Spacer(1,5)])
   continue
  st='T' if x.startswith('# ') else 'H' if x.startswith('## ') else 'S' if x.startswith('### ') else 'Q' if x.startswith('> ') else 'L' if x.startswith('- ') or x.startswith('* ') else 'B'
  txt=x[2:] if st in ('T','S') else x[3:] if st=='H' else x[2:] if st=='Q' else '• '+x[2:] if st=='L' else x
  out.append(Paragraph(inline(txt),ss[st]));i+=1
 if code:out.append(Preformatted('\n'.join(buf),ss['C']))
 return out
def page(c,d):
 c.saveState();w,h=A4
 if d.page>1:c.setStrokeColor(colors.HexColor('#D9E3E8'));c.line(18*mm,h-14*mm,w-18*mm,h-14*mm);c.setFont('DVB',7);c.setFillColor(teal);c.drawString(18*mm,h-11*mm,'PROBLEM-FIRST SOFTWARE ENGINEERING');c.setFont('DV',7);c.setFillColor(mid);c.drawRightString(w-18*mm,h-11*mm,d.title[:40])
 c.setStrokeColor(colors.HexColor('#D9E3E8'));c.line(18*mm,12*mm,w-18*mm,12*mm);c.setFont('DV',7);c.setFillColor(mid);c.drawString(18*mm,8*mm,'Learning materials • v1.0');c.drawRightString(w-18*mm,8*mm,str(d.page));c.restoreState()
def build(src,dst):
 t=(ROOT/src).read_text();title=next((x[2:] for x in t.splitlines() if x.startswith('# ')),dst);d=SimpleDocTemplate(str(OUT/dst),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=21*mm,bottomMargin=18*mm,title=title,author='Problem-First Software Engineering Curriculum');d.build(parse(t),onFirstPage=page,onLaterPages=page);print(dst)
if __name__=='__main__':
 for a,b in [('docs/student_curriculum.md','A_Student_Curriculum_Guide.pdf'),('docs/student_lesson01.md','B_Individual_Lesson_Handout.pdf'),('docs/instructor_lesson01.md','C_Instructor_Lesson_Guide.pdf'),('docs/progress_report.md','D_Student_Progress_Evidence_Report.pdf')]:build(a,b)
