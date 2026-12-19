"""Render the V4 synthesis as accessible HTML and PDF from its editable manuscript.

The result summary is descriptive; it never changes the frozen pilot score.
Requires ReportLab only for PDF rendering. No model/network calls.
"""
from pathlib import Path
import argparse
import html
import json
import re
import os
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent


def inline(value, pdf=False):
    value = html.escape(value)
    value = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',
                   (r'<link href="\2" color="#28546c"><u>\1</u></link>' if pdf
                    else r'<a href="\2">\1</a>'), value)
    value = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', value)
    value = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', value)
    return re.sub(r'`([^`]+)`', r'\1' if pdf else r'<code>\1</code>', value)


def blocks(source):
    lines=source.splitlines(); i=0
    while i < len(lines):
        line=lines[i]
        if not line.strip(): i+=1; continue
        if line.startswith('#'):
            level=len(line)-len(line.lstrip('#'))
            yield 'h'+str(level),line[level:].strip(); i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                cells=[v.strip() for v in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[-: ]+',v) for v in cells): rows.append(cells)
                i+=1
            yield 'table',rows;continue
        para=[]
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|')):
            para.append(lines[i]);i+=1
        yield 'p',' '.join(para)


def render(source):
    content=[]; heading=0
    for kind,value in blocks(source):
        if kind=='table':
            rows=[]
            for n,row in enumerate(value):
                tag='th' if n==0 else 'td'
                rows.append('<tr>'+''.join('<'+tag+(' scope="col"' if n==0 else '')+'>'+inline(v)+'</'+tag+'>' for v in row)+'</tr>')
            content.append('<div class="table"><table>'+''.join(rows)+'</table></div>')
        elif kind.startswith('h'):
            heading+=1;anchor='results' if value.startswith('5. Results') else 'section-'+str(heading);content.append('<'+kind+' id="'+anchor+'">'+inline(value)+'</'+kind+'>')
        else:content.append('<p>'+inline(value)+'</p>')
    page='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="index,follow"><link rel="canonical" href="https://portable-by-design-mplpb.games-inc-5395.chatgpt.site/v4/"><meta name="description" content="A synthesis of prompts, public records, Cast coordination and MPLPB executable boundaries, with retained comparative evidence."><title>Portable Workflows v4 · Mitchell D. McPhetridge</title><style>
    *{box-sizing:border-box}body{margin:0;background:#f7f5ef;color:#202d31;font:18px/1.65 system-ui,sans-serif}main,header,footer{max-width:1060px;margin:auto;padding:24px}nav{display:flex;flex-wrap:wrap;gap:12px}a{color:#225a49;overflow-wrap:anywhere}nav a{padding:10px;border:1px solid #b4c8bd;border-radius:8px;min-height:44px}h1{font:700 clamp(2.5rem,7vw,4.8rem)/1.1 Georgia,serif;margin-bottom:12px}h2{line-height:1.25;margin-top:2em}h3{line-height:1.4}.table{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.88em}th,td{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid #cbd5cf}th{background:#e3ece6}code{overflow-wrap:anywhere;font-size:.9em}.skip{position:absolute;left:-9999px}.skip:focus{left:8px;background:white;padding:12px}:focus-visible{outline:3px solid #965e00;outline-offset:4px}@media(max-width:600px){main,header,footer{padding:16px}body{font-size:17px}th,td{padding:8px}}@media print{header,footer{display:none}body{font-size:11pt;background:white}.table{overflow:visible}}
    </style></head><body><a class="skip" href="#paper">Skip to paper</a><header><nav aria-label="Artifact navigation"><a href="../">Artifact home</a><a href="../timeline/">Search the 2024–2026 timeline</a><a href="Portable_Workflows_v4.0.pdf">Download PDF</a><a href="https://raw.githubusercontent.com/mitchell-d00/B-Tests/main/papers/portable-workflows-v4-2026-12-19/Portable_Workflows_v4.0_complete.zip">Complete ZIP</a><a href="https://github.com/mitchell-d00/B-Tests/tree/main/docs/portable-workflows-v4">Source and study record</a></nav></header><main id="paper">'''+''.join(content)+'''</main><footer><p>Mitchell D. McPhetridge · Version 4.0 · Synthesis edition. Earlier grades and source records remain unchanged.</p></footer></body></html>'''
    (HERE/'index.html').write_text(page)


def pdf(source):
    os.environ.setdefault("SOURCE_DATE_EPOCH", str(int(datetime(2026,12,19,tzinfo=timezone.utc).timestamp())))
    from reportlab import rl_config
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,LongTable,TableStyle
    rl_config.invariant=1
    font=Path('/usr/share/fonts/truetype/dejavu')
    for name,f in [('Body','DejaVuSerif.ttf'),('BodyBold','DejaVuSerif-Bold.ttf'),('BodyItalic','DejaVuSerif-Italic.ttf'),('Sans','DejaVuSans.ttf'),('SansBold','DejaVuSans-Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(font/f)))
    pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='BodyItalic',boldItalic='BodyBold')
    blue=colors.HexColor('#203e43');gray=colors.HexColor('#53656a')
    styles={
        'p':ParagraphStyle('body',fontName='Body',fontSize=10.2,leading=14.8,spaceAfter=8,splitLongWords=True),
        'h1':ParagraphStyle('title',fontName='SansBold',fontSize=26,leading=32,spaceAfter=13,textColor=blue),
        'h2':ParagraphStyle('heading',fontName='SansBold',fontSize=13.0,leading=17.5,spaceBefore=15,spaceAfter=8,keepWithNext=True,textColor=blue),
        'h3':ParagraphStyle('subheading',fontName='SansBold',fontSize=10.5,leading=15,spaceBefore=10,spaceAfter=7,keepWithNext=True,textColor=blue),
        'cell':ParagraphStyle('cell',fontName='Sans',fontSize=8,leading=11.2,splitLongWords=True),
    }
    story=[]
    for kind,value in blocks(source):
        if kind=='table':
            rows=[[Paragraph(inline(c,True),styles['cell']) for c in row] for row in value]
            n=len(rows[0]); widths={3:[110,205,180],4:[150,115,115,115],5:[155,85,85,85,85]}.get(n,[495/n]*n)
            if value[0][0]=='Record':widths=[88,140,142,125]
            if value[0][0]=='Worked method':widths=[185,85,95,130]
            if value[0][0]=='Backend':widths=[125,135,120,115]
            if value[0][0]=='Native route':widths=[115,115,165,100]
            table=LongTable(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e6eeea')),('LINEBELOW',(0,0),(-1,0),.7,blue),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#cbd5d2')),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
            story.extend([table,Spacer(1,9)])
        else:story.append(Paragraph(inline(value,True),styles[kind]))
    def page(canvas,doc):
        canvas.saveState();canvas.setFont('Sans',8);canvas.setFillColor(gray)
        canvas.drawString(50,A4[1]-28,'Portable Workflows v4 · McPhetridge · v4.0 · 19 December 2026')
        canvas.drawRightString(A4[0]-50,26,str(doc.page));canvas.restoreState()
    doc=SimpleDocTemplate(str(HERE/'Portable_Workflows_v4.0.pdf'),pagesize=A4,leftMargin=50,rightMargin=50,topMargin=49,bottomMargin=45,title='Portable Workflows v4: Portable Workflows and Accountable Claims',author='Mitchell D. McPhetridge',subject='Philosophy of evidence and continuity with comparative workflow results; Version4 synthesis')
    doc.build(story,onFirstPage=page,onLaterPages=page)


if __name__ == "__main__":
    source=(HERE/"PORTABLE_WORKFLOWS_V4.md").read_text()
    render(source)
    pdf(source)
