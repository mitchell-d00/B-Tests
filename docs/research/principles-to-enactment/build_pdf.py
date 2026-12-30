"""Print the retained account and source index. Optional dependency: reportlab.

The PDF is a reading edition; the closed HTML/JSON additionally embed source text.
"""
import json
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether

ROOT=Path(__file__).resolve().parent


def main():
    normal=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    bold=normal.with_name('DejaVuSans-Bold.ttf')
    pdfmetrics.registerFont(TTFont('Guide',str(normal)))
    pdfmetrics.registerFont(TTFont('GuideBold',str(bold)))
    pdfmetrics.registerFontFamily('Guide',normal='Guide',bold='GuideBold',italic='Guide',boldItalic='GuideBold')
    a=json.loads((ROOT/'account.json').read_text())
    sources=json.loads((ROOT/'sources.json').read_text())['sources']
    ss=getSampleStyleSheet()
    for key in ['Normal','BodyText','Title','Heading1','Heading2','Heading3']:
        ss[key].fontName='GuideBold' if key in ['Title','Heading1','Heading2','Heading3'] else 'Guide'
        ss[key].textColor=colors.HexColor('#142d3d')
    ss['BodyText'].fontSize=9.6;ss['BodyText'].leading=14.6;ss['BodyText'].spaceAfter=9
    ss['Title'].fontSize=28;ss['Title'].leading=33;ss['Title'].alignment=TA_LEFT
    ss['Heading1'].fontSize=19;ss['Heading1'].leading=24;ss['Heading1'].spaceAfter=14
    ss['Heading2'].fontSize=13;ss['Heading2'].leading=18;ss['Heading2'].spaceBefore=10
    small=ParagraphStyle('small',parent=ss['BodyText'],fontSize=8,leading=11)
    mono=ParagraphStyle('pin',parent=small,wordWrap='CJK',textColor=colors.HexColor('#3b5966'))
    story=[]
    def p(text,style='BodyText'):
        story.append(Paragraph(escape(text),ss[style]))
    def refs(ids):
        story.append(Paragraph('Sources: '+' · '.join(f'<link href="#source-{i}">{i}</link>' for i in ids),small))
    p(a['title'],'Title');p(a['subtitle']);p(a['author']+' · v'+a['edition']+' · '+a['prepared_utc_date']+' UTC')
    p(a['relation'],'Heading2');p(a['central_claim'])
    p('Reading edition. The self-contained HTML and machine ledger include the complete retained source snapshots. This PDF preserves the account, source links, pins and limits.')
    for text in a['orientation']:p(text)
    p('Six dependencies','Heading2')
    for s in a['steps']:p(s['id']+' — '+s['title'])
    for step in a['steps']:
        story.append(PageBreak());p(step['id']+' — '+step['title'],'Heading1')
        story.append(Paragraph(escape(step['status']),small))
        p(step['literal_function'],'Heading2')
        for label,key in [('Carries forward','inherits'),('Adds','adds')]:p(label+': '+step[key])
        p(step['account']);p('Public evidence','Heading2');p(step['evidence'])
        p('Failure kept beside this step','Heading2');p(step['failure_retained']);refs(step['source_ids'])
        if 'gap' in step:p(step['gap']['status']+': '+step['gap']['description'])
    story.append(PageBreak());p('Branches and revisions','Heading1')
    for branch in a['branches']:
        p(branch['title'],'Heading2');p(branch['account']);refs(branch['source_ids'])
    p('Dates and claim roles','Heading2')
    for text in a['date_notes']:p(text)
    story.append(PageBreak());p('Three responsibilities around a covered change','Heading1')
    p(a['safeguard_scope'])
    for layer in a['safeguards']:
        p(layer['id']+' — '+layer['title'],'Heading2');p(layer['literal_function'])
        p('Authority: '+layer['authority']);p(layer['account'])
        for key in ['versions','failure_retained']:
            if key in layer:p(layer[key])
        refs(layer['source_ids'])
    story.append(PageBreak());p('Use it without the author present','Heading1')
    for i,text in enumerate(a['operating_rules'],1):p(str(i)+'. '+text)
    p('Offline packet check: python3 -B VERIFY.py. This checks document/source identity and dependency structure; it runs no model or native qualification.')
    story.append(PageBreak());p('Public sources and pin index','Heading1')
    p('Full Git commits identify source editions. An archive record or live web page without a captured immutable edition stays UNPINNED. A snapshot hash identifies retained bytes, not the truth of their assertions. Each original below is a clickable link; exact hashes and source text are in the accompanying packet.')
    for source in sources:
        block=[Paragraph(f'<a name="source-{source["id"]}"/>'+escape(source['id']+' — '+source['title']),ss['Heading2']),
               Paragraph('<link color="#075b85" href="'+escape(source['url'],{'"':'&quot;'})+'">Public original</link> · '+escape(source['retrieval_status']),small),
               Paragraph(escape(source['summary']),ss['BodyText'])]
        if 'commit' in source:block.append(Paragraph(escape(source['repository']+'@'+source['commit']+' / '+source['path']),mono))
        else:block.append(Paragraph('Remote edition: '+escape(source.get('remote_identity','UNPINNED')),small))
        for k in ['tested_runtime_commit','tested_source_commit','repair_commit','qualification','gap']:
            if k in source:block.append(Paragraph(escape(k+': '+source[k]),mono))
        story.append(KeepTogether(block));story.append(Spacer(1,3*mm))
    p('Attribution and scope','Heading1');p(a['attribution']);p(a['conclusion'])
    def footer(canvas,doc):
        canvas.saveState();canvas.setFont('Guide',7.5);canvas.setFillColor(colors.HexColor('#52636d'))
        canvas.drawString(18*mm,12*mm,'From First Perspective to Pinned Enactment · Mitchell D. McPhetridge · v1.0')
        canvas.drawRightString(192*mm,12*mm,str(doc.page));canvas.restoreState()
    doc=SimpleDocTemplate(str(ROOT/'From_First_Perspective_to_Pinned_Enactment.pdf'),
        pagesize=(210*mm,297*mm),leftMargin=18*mm,rightMargin=18*mm,topMargin=18*mm,bottomMargin=20*mm,
        title=a['title'],author=a['author'],subject=a['subtitle'])
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print('Built reading PDF; source snapshots remain in the closed HTML and JSON.')


if __name__=='__main__':main()
