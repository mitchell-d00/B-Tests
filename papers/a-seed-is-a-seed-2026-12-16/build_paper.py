"""Build the v1 paper from Markdown with Pandoc and ReportLab; no network."""
from pathlib import Path
import hashlib,html,json,re,shutil,subprocess,zipfile
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,KeepTogether

ROOT=Path(__file__).resolve().parent
STEM='A_Seed_Is_a_Seed_v1'
source=ROOT/(STEM+'.md')
fonts=Path('/usr/share/fonts/truetype/dejavu')
for name,file in [('Paper','DejaVuSerif.ttf'),('Paper-Bold','DejaVuSerif-Bold.ttf'),('Paper-Italic','DejaVuSerif-Italic.ttf'),('Paper-BoldItalic','DejaVuSerif-BoldItalic.ttf')]:
 pdfmetrics.registerFont(TTFont(name,str(fonts/file)))
pdfmetrics.registerFontFamily('Paper',normal='Paper',bold='Paper-Bold',italic='Paper-Italic',boldItalic='Paper-BoldItalic')
style=ParagraphStyle('Body',fontName='Paper',fontSize=10.5,leading=15.2,spaceAfter=8,textColor=colors.HexColor('#202428'),splitLongWords=True)
heading=ParagraphStyle('Heading',parent=style,fontName='Paper-Bold',fontSize=12.5,leading=17,spaceBefore=15,spaceAfter=8,keepWithNext=True)
cell=ParagraphStyle('Cell',parent=style,fontSize=9,leading=12,spaceAfter=0)
title=ParagraphStyle('Title',parent=style,fontName='Paper-Bold',fontSize=26,leading=32,alignment=TA_CENTER,spaceAfter=12)
sub=ParagraphStyle('Subtitle',parent=style,fontSize=12.5,leading=18,alignment=TA_CENTER,spaceAfter=12)
meta=ParagraphStyle('Meta',parent=style,fontSize=10,leading=15,alignment=TA_CENTER,spaceAfter=6)

def markup(text):
 text=html.escape(text)
 text=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',text)
 text=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',text)
 return text

text=source.read_text();body=text.split('---',2)[2].strip()
story=[Paragraph('A Seed Is a Seed',title),Paragraph('Possibility, Evidence, and Continuity<br/>in Human–AI Work',sub),Paragraph('Mitchell D. McPhetridge',meta),Paragraph('16 December 2026 · Version 1.0',meta),Spacer(1,14)]
for block in re.split(r'\n\s*\n',body):
 if block.startswith('## '):story.append(Paragraph(markup(block[3:]),heading))
 elif block.startswith('|'):
  rows=[line for line in block.splitlines() if not re.match(r'^\|[ :|\-]+\|$',line)]
  data=[[Paragraph(markup(c.strip()),cell) for c in line.strip('|').split('|')] for line in rows]
  widths=[123,159,177] if len(data[0])==3 else [139,320]
  table=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
  table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e9edef')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#74848a')),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#ccd3d6')),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
  story.extend([KeepTogether([table]) if len(data[0])==2 else table,Spacer(1,10)])
 else:story.append(Paragraph(markup(block.replace('\n',' ')),style))

def decorate(canvas,doc):
 canvas.saveState();canvas.setFont('Paper',8);canvas.setFillColor(colors.HexColor('#59656b'))
 if doc.page>1:canvas.drawString(68,A4[1]-35,'A Seed Is a Seed · McPhetridge · v1.0')
 canvas.drawRightString(A4[0]-68,32,str(doc.page));canvas.restoreState()

doc=SimpleDocTemplate(str(ROOT/(STEM+'.pdf')),pagesize=A4,leftMargin=68,rightMargin=68,topMargin=57,bottomMargin=55,title='A Seed Is a Seed',author='Mitchell D. McPhetridge',subject='Possibility, Evidence, and Continuity in Human–AI Work',invariant=1)
doc.build(story,onFirstPage=decorate,onLaterPages=decorate)
for target,fmt in [(STEM+'.docx','docx'),(STEM+'.txt','plain')]:
 subprocess.run(['pandoc',str(source),'-t',fmt,'--standalone','-o',str(ROOT/target)],check=True)
subprocess.run(['pandoc',str(source),'--standalone','--embed-resources','-t','html5','-o',str(ROOT/(STEM+'.html'))],check=True)
files=[p for p in sorted(ROOT.rglob('*')) if p.is_file() and p.name not in {'MANIFEST.sha256','verification.json'} and p.suffix!='.zip']
(ROOT/'MANIFEST.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(ROOT))+'\n' for p in files))
print('Built PDF, DOCX, plain text and HTML from',source.name)
