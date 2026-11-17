"""Regenerate the project's PDF exports and vector system diagram.

Requires reportlab, Pillow and Poppler (pdftoppm). Run from any directory.
"""
from pathlib import Path
import html
import re
import subprocess

from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted,
    KeepTogether,
)

ROOT = Path(__file__).resolve().parents[1]
FONT = Path('/usr/share/fonts/truetype/dejavu')
if not FONT.exists():
    FONT = Path('/home/rbj/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/libreoffice-headless/libreoffice/share/fonts/truetype')
for name, file in [('DV','DejaVuSans.ttf'),('DVB','DejaVuSans-Bold.ttf'),('DVI','DejaVuSans-Oblique.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FONT/file)))
pdfmetrics.registerFontFamily('DV', normal='DV', bold='DVB', italic='DVI', boldItalic='DVB')
INK=colors.HexColor('#172c43')
BLUE=colors.HexColor('#155b85')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyK',fontName='DV',fontSize=9,leading=13,spaceAfter=7,textColor=INK))
styles.add(ParagraphStyle(name='TitleK',parent=styles['BodyK'],fontName='DVB',fontSize=19,leading=24,spaceAfter=15))
styles.add(ParagraphStyle(name='HeadK',parent=styles['BodyK'],fontName='DVB',fontSize=12,leading=16,spaceBefore=12,spaceAfter=7,keepWithNext=True,textColor=BLUE))
styles.add(ParagraphStyle(name='SmallK',parent=styles['BodyK'],fontSize=7.4,leading=10,spaceAfter=0))
styles.add(ParagraphStyle(name='CodeK',parent=styles['BodyK'],fontSize=6.2,leading=10))

def inline(s):
    s=s.replace('—','-').replace('–','-').replace('\u2011','-')
    s=html.escape(s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:'<link href="'+m[2]+'" color="#155b85">'+m[1]+'</link>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'`([^`]+)`',r'\1',s)
    return s

def footer(c,doc):
    c.saveState()
    w,h=doc.pagesize
    c.setStrokeColor(colors.HexColor('#d4dfe8')); c.line(38,32,w-38,32)
    c.setFont('DV',7); c.setFillColor(BLUE)
    c.drawString(38,21,'Kubit | Plan revision: 31 October 2026')
    c.drawRightString(w-38,21,str(doc.page))
    c.restoreState()

def sync_mobile_bom():
    """Derive the readable mobile worksheet from the canonical table."""
    lines=(ROOT/'BOM_WORKSHEET.md').read_text().splitlines()
    out=[]; i=0
    while i<len(lines):
        if lines[i].startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                rows.append([v.strip() for v in lines[i].strip().strip('|').split('|')])
                i+=1
            headers=rows[0]
            for row in rows[2:]:
                if headers[0]=='ID':
                    out+=['### '+row[0]+' — '+row[1], '']
                    labels=['Quantity per kit','Owned','Supplier/SKU','Unit price (₦)','Extended price (₦)','Unit mass (g)']
                    values=row[2:]
                else:
                    out+=['### '+row[0], '']
                    labels=headers[1:]; values=row[1:]
                out.extend('- '+label+': '+value for label,value in zip(labels,values))
                out.append('')
        else:
            out.append(lines[i]); i+=1
    (ROOT/'BOM_WORKSHEET_MOBILE.md').write_text('\n'.join(out)+'\n')

def render_markdown(path):
    is_bom=path.stem=='BOM_WORKSHEET'
    body=ParagraphStyle(name='ExportBody',parent=styles['BodyK'],
                        fontSize=8.7 if is_bom else 9,
                        leading=12 if is_bom else 13,
                        spaceAfter=6 if is_bom else 7,
                        allowWidows=0,allowOrphans=0)
    size=landscape(A4) if is_bom else A4
    doc=SimpleDocTemplate(str(path.with_suffix('.pdf')),pagesize=size,leftMargin=38,rightMargin=38,topMargin=36,bottomMargin=45,title=path.stem.replace('_',' '),author='Kubit')
    lines=path.read_text().splitlines(); flow=[]; i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1; continue
        if line.startswith('```'):
            i+=1; code=[]
            while i<len(lines) and not lines[i].startswith('```'): code.append(lines[i]); i+=1
            flow.append(Preformatted('\n'.join(code),styles['CodeK'])); i+=1; continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\-\s]+',c) for c in cells): rows.append(cells)
                i+=1
            width=size[0]-76
            widths=[24,230,42,60,133,69,85,width-643] if len(rows[0])==8 else [width*.29,width*.15,width*.24,width*.32]
            data=[[Paragraph(inline(c),styles['SmallK']) for c in row] for row in rows]
            table=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([
                ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e1edf5')),
                ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f5f8fa')]),
                ('GRID',(0,0),(-1,-1),.35,colors.HexColor('#ccd7e1')),
                ('VALIGN',(0,0),(-1,-1),'TOP'),
                ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
                ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),
            ])); flow.extend([table,Spacer(1,10)]); continue
        if line.startswith('#'):
            level=len(line)-len(line.lstrip('#'))
            para=Paragraph(inline(line[level:].strip()),styles['TitleK' if level==1 else 'HeadK'])
            if 'BOM_WORKSHEET' in path.stem and level==2:
                next_line=i+1
                while next_line<len(lines) and not lines[next_line].strip():
                    next_line+=1
                if next_line<len(lines) and not lines[next_line].startswith(('#','|','- ','```')):
                    flow.append(KeepTogether([para,Paragraph(inline(lines[next_line]),body)]))
                    i=next_line+1
                    continue
            if path.stem=='BOM_WORKSHEET_MOBILE' and level==3:
                chunk=[para]; i+=1
                while i<len(lines) and (not lines[i].strip() or lines[i].startswith('- ')):
                    if lines[i].strip(): chunk.append(Paragraph(inline(lines[i][2:]),styles['BodyK']))
                    i+=1
                flow.append(KeepTogether(chunk)); continue
            flow.append(para); i+=1; continue
        if line=='---': flow.append(Spacer(1,8)); i+=1; continue
        if line.startswith('>'): line=line.lstrip('> ').strip()
        if line:
            if line.startswith('- '): line='• '+line[2:]
            paragraph_style=body
            if line.startswith('**Milestone') or line.startswith('**Final —'):
                paragraph_style=ParagraphStyle(name='LabelK',parent=body,keepWithNext=True)
            para=Paragraph(inline(line),paragraph_style)
            flow.append(KeepTogether([para]) if 'BOM_WORKSHEET' in path.stem else para)
        i+=1
    doc.build(flow,onFirstPage=footer,onLaterPages=footer)

def diagram():
    w,h=1000,650
    c=canvas.Canvas(str(ROOT/'BLOCK_DIAGRAM.pdf'),pagesize=(w,h))
    c.setTitle('Kubit system block diagram - classic ESP32 and ESP-Drone apps')
    c.setFillColor(INK); c.setFont('DVB',24)
    c.drawString(30,610,'Kubit microdrone - system block diagram')
    c.setFont('DV',12); c.setFillColor(BLUE)
    c.drawString(30,585,'Classic ESP32 + ESP-Drone firmware | Existing iOS and Android apps | 31 October 2026')
    def box(x,y,bw,bh,title,body,tint='#eaf3fa'):
        c.setFillColor(colors.HexColor(tint)); c.setStrokeColor(BLUE)
        c.roundRect(x,y,bw,bh,8,fill=1,stroke=1)
        p=Paragraph('<b>'+title+'</b><br/>'+body,ParagraphStyle(name='box',fontName='DV',fontSize=11,leading=15,alignment=1,textColor=INK))
        _,ph=p.wrap(bw-18,bh-12); p.drawOn(c,x+9,y+(bh-ph)/2)
    def arrow(points,label=None,labelxy=None,both=False):
        c.setStrokeColor(BLUE); c.setFillColor(BLUE); c.setLineWidth(1.7)
        p=c.beginPath(); p.moveTo(*points[0])
        for xy in points[1:]: p.lineTo(*xy)
        c.drawPath(p)
        import math
        def head(a,b):
            angle=math.atan2(b[1]-a[1],b[0]-a[0]); q=c.beginPath(); q.moveTo(*b)
            for off in [.5,-.5]: q.lineTo(b[0]-8*math.cos(angle+off),b[1]-8*math.sin(angle+off))
            q.close(); c.drawPath(q,fill=1,stroke=0)
        head(points[-2],points[-1])
        if both: head(points[1],points[0])
        if label:
            label_width=pdfmetrics.stringWidth(label,'DV',9)
            c.setFillColor(colors.white)
            c.rect(labelxy[0]-label_width/2-3,labelxy[1]-2,label_width+6,13,fill=1,stroke=0)
            c.setFillColor(BLUE)
            c.setFont('DV',9); c.drawCentredString(*labelxy,label)
    box(30,455,175,85,'AOKoda CX405 charger','4.20 V LiPo mode<br/>BT2.0 adapter required','#fff3e5')
    box(30,335,175,85,'BETAFPV BT2.0','1S 550 mAh LiHV<br/>Charged only to 4.20 V','#fff3e5')
    box(255,335,175,85,'6MOS 1S protection','Separate protection board<br/>Approval / validation pending','#fff3e5')
    box(480,335,175,85,'Power disconnect / bus','Protected 1S supply<br/>Common ground','#fff3e5')
    box(480,455,175,85,'MT3608 boost','Proposed 5 V output<br/>Verify selected board input','#fff3e5')
    box(725,455,245,85,'Classic ESP32 board','ESP32-WROOM-32 family<br/>Adapted ESP-Drone firmware')
    box(725,335,245,85,'MPU-6050','I2C + data-ready interrupt<br/>Attitude sensing')
    box(725,175,245,100,'Existing ESP-Drone apps','iOS and Android phones<br/>Local Wi-Fi: CRTP over UDP<br/>Installation / operation to test','#f2edfc')
    box(480,175,175,100,'4 low-side channels','AO3400 SOT-23 carrier<br/>150 ohm gates / 10k pull-downs<br/>Motor flyback protection','#edf8ec')
    box(255,175,175,100,'4 x 8520 motors','Brushed, 1S power<br/>2 CW + 2 CCW','#edf8ec')
    box(30,175,175,100,'4 x 45 mm propellers','Matched to motors<br/>3D-printed frame','#edf8ec')
    arrow([(205,377),(255,377)],both=True)
    arrow([(205,497),(235,497),(235,405),(255,405)])
    arrow([(430,377),(480,377)])
    arrow([(568,420),(568,455)])
    arrow([(655,497),(725,497)])
    arrow([(847,455),(847,420)],both=True)
    arrow([(568,335),(568,310),(342,310),(342,275)],'Protected 1S to motor +',(420,314))
    arrow([(725,475),(690,475),(690,250),(655,250)],'4 x 3.3 V PWM',(682,287))
    arrow([(955,455),(985,455),(985,225),(970,225)],both=True)
    arrow([(430,225),(480,225)])
    c.setFont('DV',7); c.drawCentredString(455,211,'Motor -')
    c.drawCentredString(455,201,'to drain')
    arrow([(255,225),(205,225)])
    c.setFillColor(INK); c.setFont('DVB',11)
    c.drawString(30,125,'Version one: stabilized manual flight + guided assembly, sensor and motor lessons')
    c.setFont('DV',10)
    notes=[
        'Exact classic ESP32 board, GPIO mapping, input supply and mass remain to be confirmed.',
        'AO3400 sources share protected return with ESP32; motor power does not use the 5 V boost.',
        'Altitude/position hold needs additional sensors. Validate app link loss, motor stop and airframe tuning.',
        'Firmware: GPL-3.0 source-delivery obligations apply. App licenses must be reviewed separately.',
        'Build one bench channel, then the carrier; validate current, temperature, mass and both apps before flight.',
    ]
    for j,n in enumerate(notes): c.drawString(30,103-j*18,n)
    c.showPage(); c.save()
    subprocess.run(['pdftoppm','-scale-to','2000','-singlefile','-png',str(ROOT/'BLOCK_DIAGRAM.pdf'),str(ROOT/'BLOCK_DIAGRAM')],check=True)

if __name__=='__main__':
    import sys
    names=sys.argv[1:] or ['BUILD_PLAN_FORM','BUILD_PLAN_DRAFT','BUILD_PLAN_SUBMISSION','BOM_WORKSHEET','BOM_WORKSHEET_MOBILE','PROJECT_HANDOFF','FORGE_BOM_REQUEST','COWRYWISE_APPLICATION','BLOCK_DIAGRAM']
    if 'BOM_WORKSHEET_MOBILE' in names:
        sync_mobile_bom()
    for name in names:
        if name=='BLOCK_DIAGRAM':
            diagram()
            print('Rendered BLOCK_DIAGRAM.pdf and BLOCK_DIAGRAM.png')
            continue
        render_markdown(ROOT/(name+'.md'))
        print('Rendered',name+'.pdf')
