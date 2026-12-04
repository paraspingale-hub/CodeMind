from pathlib import Path
import re, json, hashlib, shutil, math
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle
from pypdf import PdfReader, PdfWriter
from pack_content import TECH, QA, BUSINESS, COMPETITORS, SLIDES, WEB, P, H, B, T

HERE=Path(__file__).resolve().parent
OUT=HERE.parent
ROOT=OUT.parents[2]
TMP=ROOT/'tmp/pdfs'
NAVY=colors.HexColor('#12283E'); TEAL=colors.HexColor('#008C91')
INK=colors.HexColor('#233548'); GRAY=colors.HexColor('#53677B')
LIGHT=colors.HexColor('#EEF4F7'); AMBER=colors.HexColor('#AA641B')
WHITE=colors.white
fontdir=Path('/System/Library/Fonts/Supplemental')
for name,filename in [('Body','Arial.ttf'),('Body-Bold','Arial Bold.ttf'),('Body-Italic','Arial Italic.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(fontdir/filename)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Body-Bold',italic='Body-Italic',boldItalic='Body-Bold')

STYLES={
 'p':ParagraphStyle('body',fontName='Body',fontSize=10.2,leading=14.8,textColor=INK,spaceAfter=9),
 'h':ParagraphStyle('subheading',fontName='Body-Bold',fontSize=12,leading=16,textColor=TEAL,spaceBefore=7,spaceAfter=7),
 'b':ParagraphStyle('bullet',fontName='Body',fontSize=10.2,leading=14.8,textColor=INK,leftIndent=11,firstLineIndent=-9,spaceAfter=8),
 'cell':ParagraphStyle('cell',fontName='Body',fontSize=9.1,leading=12.6,textColor=INK),
 'th':ParagraphStyle('th',fontName='Body-Bold',fontSize=9.3,leading=12.6,textColor=WHITE),
 'source':ParagraphStyle('source',fontName='Body',fontSize=7.5,leading=10,textColor=GRAY),
 'q':ParagraphStyle('question',fontName='Body-Bold',fontSize=11.2,leading=15.6,textColor=NAVY),
 'proof':ParagraphStyle('proof',fontName='Body',fontSize=9.1,leading=12.6,textColor=TEAL),
}
TEST='Fresh checks on 4 December 2026: <b>598 Python tests passed</b>, with two dependency warnings, in 325.93 seconds; <b>51 extension offline tests passed</b>, including TypeScript compilation. Further answer-generation changes appeared afterward (TECH 13); these counts do not qualify the later edits. No live-model, VS Code host or clean-machine test was rerun here.'
TESTSHORT='598 Python tests and 51 extension tests passed earlier in this task; later edits need requalification.'

def subst(s): return s.replace('{{TEST_RESULTS}}',TEST).replace('{{TEST_RESULTS_SHORT}}',TESTSHORT)
def para(c,text,x,y,width,style):
    p=Paragraph(subst(text),style); _,h=p.wrap(width,1500); p.drawOn(c,x,y-h); return y-h

def header(c,title,label,page_no,total,section,W=595.28,H=841.89):
    c.setFillColor(NAVY); c.rect(0,H-12,W,12,fill=1,stroke=0)
    c.setFillColor(TEAL); c.setFont('Body-Bold',9); c.drawString(46,H-42,label)
    y=para(c,escape(title),46,H-56,W-92,ParagraphStyle('title',fontName='Body-Bold',fontSize=23,leading=28,textColor=NAVY))
    c.setStrokeColor(colors.HexColor('#D7E3E9')); c.line(46,50,W-46,50)
    c.setFont('Body',8); c.setFillColor(GRAY)
    c.drawString(46,33,'CODEMIND  /  BOARD PREPARATION  /  04 DEC 2026')
    c.drawRightString(W-46,33,f'{section}  |  {page_no:02}/{total:02}')
    return y-20

def table(c,b,x,y,width,scale=1):
    _,headers,rows,widths=b
    if widths: widths=[w*width/sum(widths) for w in widths]
    else: widths=[width/len(headers)]*len(headers)
    cell=ParagraphStyle('scaledcell',parent=STYLES['cell'],fontSize=STYLES['cell'].fontSize*scale,leading=STYLES['cell'].leading*scale)
    data=[[Paragraph(escape(v),STYLES['th']) for v in headers]]
    data.extend([[Paragraph(subst(escape(str(v))),cell) for v in row] for row in rows])
    t=Table(data,colWidths=widths,hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),NAVY),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[LIGHT,colors.white]),
        ('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),
        ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
        ('LINEBELOW',(0,0),(-1,0),.6,TEAL),
    ]))
    _,h=t.wrap(width,2000); t.drawOn(c,x,y-h); return y-h-12

def render_page(c,data,number,total,section):
    W,H=595.28,841.89
    y=header(c,data['title'],data.get('label',section),number,total,section)
    c.bookmarkPage(f'p{number}'); c.addOutlineEntry(data['title'],f'p{number}',0,False)
    source=Paragraph(escape(data['source']),STYLES['source'])
    _,sh=source.wrap(W-92,1000)
    floor=65+sh+12
    for b in data['blocks']:
        typ=b[0]
        if typ in ('p','h','b'):
            style=STYLES[typ]
            y-=style.spaceBefore
            y=para(c,('&#8226; '+b[1]) if typ=='b' else b[1],46,y,W-92,style)-style.spaceAfter
        elif typ=='table': y=table(c,b,46,y,W-92)
        elif typ=='qa':
            _,n,q,a,proof=b
            y=para(c,f'<font color="#008C91">{n}</font>  {escape(q)}',46,y,W-92,STYLES['q'])-7
            y=para(c,escape(a),46,y,W-92,STYLES['p'])-7
            y=para(c,'<b>Evidence / follow-up:</b> '+escape(proof),46,y,W-92,STYLES['proof'])-16
            c.setStrokeColor(colors.HexColor('#D7E3E9')); c.line(46,y+7,W-46,y+7)
        elif typ=='web':
            _,code,title,url=b
            y=para(c,f'<b>{code}  {escape(title)}</b>',46,y,W-92,STYLES['p'])-3
            y=para(c,f'<link href="{escape(url)}" color="#008C91">{escape(url)}</link>',46,y,W-92,STYLES['source'])-16
        else: raise ValueError(typ)
    if y<floor: raise RuntimeError(f'OVERFLOW {section} p{number}: {data["title"]}: bottom {y:.1f} < {floor:.1f}')
    source.drawOn(c,46,65)
    c.showPage()

def document(filename,pages,section):
    c=canvas.Canvas(str(OUT/filename),pagesize=(595.28,841.89))
    c.setTitle('CodeMind - '+section); c.setAuthor('CodeMind project preparation')
    for i,p in enumerate(pages,1): render_page(c,p,i,len(pages),section)
    c.save()

# Diagram coordinates use a top-left origin in an 860 x 410 logical canvas.
# Edges are defined explicitly so the drawings stay editable and auditable.
def node(id,x,y,title,body,w=235,h=76,tone='normal'): return dict(id=id,x=x,y=y,w=w,h=h,title=title,body=body,tone=tone)
def edge(a,b,ap='r',bp='l',label='',via=None,dashed=False): return dict(a=a,b=b,ap=ap,bp=bp,label=label,via=via,dashed=dashed)
DIAGRAMS=[]
def diagram(id,title,subtitle,nodes,edges,notes,source): DIAGRAMS.append(dict(id=id,title=title,subtitle=subtitle,nodes=nodes,edges=edges,notes=notes,source=source))

diagram('D1','Deployment and major runtime connections','Active local path; legacy cloud code is a separate compatibility concern.',[
node('ui',15,25,'VS Code extension','Webview -> TypeScript host\nTrusted repository and source navigation'),
node('api',310,25,'FastAPI engine','127.0.0.1:8000\nSession-token authenticated HTTP'),
node('store',605,25,'Repository knowledge','SQLite metadata + FTS5 + graph\nVector journal + FAISS; .codemind'),
node('checker',15,200,'Node / TypeScript checker','Subprocess JSON bridge\nTree-sitter spans -> resolved bindings'),
node('model',310,200,'Local Ollama model','127.0.0.1:11434\nQwen 9B default; shared inference lock'),
node('disk',605,200,'Saved repository files','Hash, path, line and freshness checks\nWatchdog events + periodic audit'),
node('old',15,325,'Legacy / optional surfaces','Older RAG / OpenRouter code; gated docs\nNot the default local chat path',w=825,h=62,tone='warn')
],[edge('ui','api',label='HTTP / NDJSON'),edge('api','store',label='pin + query'),edge('api','model','b','t',label='verified context'),edge('api','checker','b','t',via=[(427,145),(132,145)],label='index-time binding'),edge('store','disk','b','t',label='source validation')],
['Normal answering does not call a separate Node web service or active remote Qdrant server.','Initial dependency/model downloads may use the network; offline readiness is a separate release test.'],
'ai-engine/api.py; extension/src/serverManager.ts; knowledge_base/graph.py:79; config.py:153; local_model_policy.py')

diagram('D2','Indexing and atomic publication','Both evidence channels must be ready before a new knowledge generation is selected.',[
node('root',15,15,'1. Register saved repository','Validate root + identity\nTrust gate in extension'),
node('observe',310,15,'2. Observe inventory','Git ignores, size, sensitive files\nSaved-file hashes and source digest'),
node('stage',605,15,'3. Stage next generation','Reuse compatible previous records\nFind changed/deleted + affected files'),
node('build',605,160,'4. Build representations','Chunks -> embeddings / FTS\nJS/TS -> parser/checker -> graph'),
node('audit',310,160,'5. Validate generation','Metadata/vector consistency\nRe-observe sources; reject drift'),
node('publish',15,160,'6. Atomic publication','Manifest + active_snapshot.json\nNo partial stage becomes active'),
node('reader',15,305,'7. Reader pins generation','Read one consistent knowledge view\nGeneration reader lock'),
node('answer',310,305,'8. Retrieval / answering','Read metadata, vectors and graph\nRecheck current saved sources'),
node('gc',605,305,'9. Retire inactive state','Preserve selected/relevant generations\nSkip deletion while a reader holds lock')
],[edge('root','observe'),edge('observe','stage'),edge('stage','build','b','t'),edge('build','audit','l','r'),edge('audit','publish','l','r'),edge('publish','reader','b','t'),edge('reader','answer'),edge('answer','gc',label='reader release')],
['Generation validation or a source race prevents publication; the previous generation is retained, but freshness can still be false.','Embedding reuse saves work; metadata/vector copying and dependency expansion still have cost.'],
'knowledge_base/synchronization.py:70,146,171,232; ai-engine/indexer.py:201; knowledge_base/chunking.py:97')

diagram('D3','Normal chat: question to a verified final response','The default UI uses /ask/stream; /ask shares the answer logic.',[
node('ask',15,10,'1. Question + session','Static intent / follow-up resolution\nExplicit unsupported-file handling',h=68),
node('plan',310,10,'2. Pin and plan','Snapshot, target and scope\nExact / keyword / semantic / graph',h=68),
node('retrieve',605,10,'3. Retrieve evidence','Bound, filter, rank and fuse\nCheck snapshot freshness',h=68),
node('evidence',605,120,'4. Verify source context','Hash + range + redaction\nEmit verified source locations',h=68),
node('choose',310,120,'5. Choose answer path','Deterministic answer or exact cache?\nOtherwise generate from evidence',h=68),
node('model',15,120,'6. Local generation if needed','Ollama JSON claims + support refs\nNo unchecked token stream to user',h=68),
node('validate',15,240,'7. Validate claims / quotes','Schema, IDs, literal quote checks\nNot a proof of semantic entailment',h=68),
node('fresh',310,240,'8. Final freshness checks','Recheck current evidence + repo\nDiscard if saved source changed',h=68),
node('final',605,240,'9. Final response','Citations, warnings and diagnostics\nRecord bounded successful context',h=68),
node('fail',15,345,'Any failed evidence / model / freshness gate','Clarify an ambiguous target; show verified-evidence fallback or stale/insufficient status. Never present an unvalidated draft as the final answer.',w=825,h=55,tone='warn')
],[edge('ask','plan'),edge('plan','retrieve'),edge('retrieve','evidence','b','t'),edge('evidence','choose','l','r'),edge('choose','model','l','r',label='needs model'),edge('model','validate','b','t'),edge('validate','fresh'),edge('choose','fresh','b','t',label='valid hit / static'),edge('fresh','final'),edge('validate','fail','b','t',via=[(132,327),(427,327)],dashed=True)],
['Cached generated claims are independently revalidated. Similar wording is not automatically reused.','Source locations may arrive early; final prose waits for validation. In-flight cancellation is cooperative.'],
'ai-engine/api.py:908,964; ai-engine/answers.py:64,117,144,189,441; extension/src/serverManager.ts:174')

diagram('D4','Opt-in hybrid query and evidence package','Explicit requirements and bounded engines; default-off in the extension and backend.',[
node('request',15,10,'Versioned hybrid request','/v1/hybrid/query\nQuestion, scope, limits, session',h=65),
node('plan',310,10,'Understand + route','Intents, canonical entities, requirements\nPin snapshot; plan bounded operations',h=65),
node('exec',605,10,'MultiEngineExecutor','Dispatch declared operations\nPreserve dependent requirements',h=65),
node('rule',15,135,'Rule engine','Deterministic source facts / contracts\nSupported operations only',h=65),
node('graph',310,135,'Graph engine','Resolved relationships and paths\nUnknown stays unknown',h=65),
node('semantic',605,135,'Semantic engine','Exact / keyword / vector channels\nCandidate retrieval, not graph proof',h=65),
node('aggregate',15,275,'EvidenceAggregator','Canonical proofs + source validation\nEvidencePackage: coverage / conflicts',h=76),
node('gen',310,275,'Optional GraphRagGenerator','Only sufficiently supported explanations\nLocal model + presentation safety',h=76),
node('present',605,275,'Presentation + source recheck','Quick / standard / deep view\nBounded navigation handle; no new model',h=76)
],[edge('request','plan'),edge('plan','exec'),edge('exec','semantic','b','t'),edge('exec','graph','b','t',via=[(722,102),(427,102)]),edge('exec','rule','b','t',via=[(722,90),(132,90)]),edge('rule','aggregate','b','t'),edge('graph','aggregate','b','t',via=[(427,235),(132,235)]),edge('semantic','aggregate','b','t',via=[(722,249),(132,249)]),edge('aggregate','gen'),edge('gen','present')],
['Deterministic responses can bypass model generation. Insufficient/ambiguous/stale requirements remain explicit.','Presentation/source routes validate an owned cached handle and current snapshot; deeper display is not new retrieval.'],
'ai-engine/hybrid_api.py:70; query_system/orchestration.py:192; executor.py:46; evidence_aggregation.py:61; graph_rag.py:55')

diagram('D5','Save, refresh and stale-answer rejection','The disk state is authoritative; an unsaved editor buffer is not part of the snapshot.',[
node('save',15,20,'Developer saves file','New saved bytes / deletion / rename\nBranch or HEAD change can matter'),
node('watch',310,20,'Detect changes','Native watcher + periodic hash audit\nDebounce and reconcile missed events'),
node('job',605,20,'Coalesce / run index job','One heavy index run at a time\nStage and validate new generation'),
node('publish',605,175,'Publish ready generation','Atomically switch active pointer\nOld data protected by reader locks'),
node('query',310,175,'New query freshness gate','Observe source digest + snapshot\nKnown stale -> no generation'),
node('return',15,175,'Return current evidence','Answer only after source rechecks\nFollow-up context checked again'),
node('inflight',15,320,'Already-running query / old answer handle','If sources changed after retrieval, final validation discards the answer. Cached answer/source navigation must revalidate; it cannot silently reuse stale authority.',w=825,h=65,tone='warn')
],[edge('save','watch'),edge('watch','job'),edge('job','publish','b','t'),edge('publish','query','l','r'),edge('query','return','l','r'),edge('return','inflight','b','t',via=[(132,286),(427,286)],label='race check')],
['A 5-second audit setting is not a five-second completion guarantee; load and indexing work affect readiness.','Index failure can leave the last generation on disk while the system correctly reports that it is stale or unavailable.'],
'knowledge_base/synchronization.py:183,198,232,381; ai-engine/api.py:221,243,964; ai-engine/hybrid_api.py:fresh_cached')

diagram('D6','Memory and cache are different kinds of state','All code claims still return to current repository evidence.',[
node('panel',15,15,'Open-panel ChatWindow','32 sessions; 8 stored turns\nRecent target/topics; process-local'),
node('facts',310,15,'Repository memory','Saved source-linked facts\nRepeated-question observations'),
node('pref',605,15,'Personal preferences','Machine-local style preferences\nNot code evidence'),
node('resolve',15,165,'Resolve question context','Use unambiguous fresh target\nStale/ambiguous -> clarification'),
node('evidence',310,165,'Retrieve and verify source','New current hashes + ranges\nNeither memory nor model is authority'),
node('cache',605,165,'Exact-answer cache','Question + evidence + model + policy\n256 entries / 16 MiB / 1 hour defaults'),
node('answer',310,315,'Answer / presentation','Revalidate cached claims or generate\nFinal repository freshness check'),
node('handle',605,315,'Hybrid navigation handle','32 entries / 8 MiB / 300s\nSeparate process-local cache')
],[edge('panel','resolve','b','t'),edge('facts','evidence','b','t',label='notes to check'),edge('resolve','evidence'),edge('pref','cache','b','t',label='key / style'),edge('evidence','cache',label='exact identity'),edge('cache','answer','b','t',via=[(722,278),(480,278),(480,300),(427,300)]),edge('evidence','answer','b','t'),edge('answer','handle',label='hybrid view')],
['Only the temporary panel context is meant to preserve conversational turns; persisted counts/facts are a separate product behavior.','An engine restart loses in-memory context/handles; local knowledge and persistent caches can survive, subject to validation.'],
'knowledge_base/conversation_memory.py:29,120,175; knowledge_base/cache.py:12; ai-engine/answers.py:144; hybrid_api.py:37')

diagram('D7','Trust boundaries and data movement','Source is untrusted data even though the product is local.',[
node('repo',15,20,'Untrusted repository input','Files, comments, names, config\nIgnore/size/secret/symlink checks'),
node('engine',310,20,'Local engine boundary','Loopback + token + Host validation\nCanonical paths and source hashes'),
node('ui',605,20,'Editor / rendering boundary','Workspace Trust; webview CSP\nValidate source navigation'),
node('store',15,185,'Local persistence','Private permissions + Git exclusion\nSource-derived data remains sensitive'),
node('model',310,185,'Local model boundary','Untrusted evidence in prompt\nJSON and quote validation on return'),
node('final',605,185,'Published answer boundary','No unsupported draft publication\nCitations do not prove all reasoning'),
node('network',15,330,'Separate provisioning and legacy network surface','Package/model downloads and legacy cloud-capable utilities must be inventoried for an offline deployment. Local API controls are not SSO, tenant isolation or compliance certification.',w=825,h=65,tone='warn')
],[edge('repo','engine',label='checked source'),edge('engine','ui',label='HTTP response'),edge('engine','store','b','t',via=[(427,132),(132,132)],label='local records'),edge('engine','model','b','t',label='source context'),edge('model','final',label='validate + fresh'),edge('final','ui','t','b',label='render')],
['A same-user process may read local files and token. Ignore rules are not encryption; redaction is not a perfect secret detector.','No independent penetration test, air-gap qualification or enterprise compliance assessment was performed for this pack.'],
'ai-engine/api.py:84,97,122; extension/src/extension.ts:633; sourceNavigation.ts; answers.py:64; local_model_policy.py')

def draw_diagram(c,d,x,y,width,height):
    # y is bottom, with positions in each diagram using top-down layout.
    logical_height=d.get('height',410)
    font_scale=d.get('font_scale',1)
    c.saveState(); c.translate(x,y); c.scale(width/860,height/logical_height)
    nodes={n['id']:n for n in d['nodes']}
    def pos(n,port):
        return {'l':(n['x'],n['y']+n['h']/2),'r':(n['x']+n['w'],n['y']+n['h']/2),
          't':(n['x']+n['w']/2,n['y']),'b':(n['x']+n['w']/2,n['y']+n['h'])}[port]
    # Edges first, nodes cover line endpoints cleanly.
    for e in d['edges']:
        start=pos(nodes[e['a']],e['ap']); end=pos(nodes[e['b']],e['bp'])
        pts=[start]+(e['via'] or [])+[end]
        c.setStrokeColor(TEAL if not e['dashed'] else AMBER); c.setLineWidth(1.4)
        c.setDash(4,3) if e['dashed'] else c.setDash()
        path=c.beginPath(); path.moveTo(pts[0][0],logical_height-pts[0][1])
        for px,py in pts[1:]:path.lineTo(px,logical_height-py)
        c.drawPath(path)
        ax,ay=pts[-2]; bx,by=pts[-1]; angle=math.atan2(by-ay,bx-ax)
        c.setDash(); c.setFillColor(TEAL if not e['dashed'] else AMBER)
        p=c.beginPath();p.moveTo(bx,logical_height-by)
        for da in (-.45,.45):
            p.lineTo(bx-7*math.cos(angle+da),logical_height-(by-7*math.sin(angle+da)))
        p.close();c.drawPath(p,fill=1,stroke=0)
        if e['label']:
            # Label on the longest edge segment, offset from the line.
            a,b=max(zip(pts,pts[1:]),key=lambda ab:math.dist(*ab))
            mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
            if abs(a[0]-b[0])<1:
                lx,ly=mx+7,logical_height-my
            else: lx,ly=mx-pdfmetrics.stringWidth(e['label'],'Body',8)/2,logical_height-my+6
            c.setFont('Body',8);c.setFillColor(GRAY);c.drawString(lx,ly,e['label'])
    for n in d['nodes']:
        nx,ny=n['x'],logical_height-n['y']-n['h']
        c.setFillColor(colors.HexColor('#FFF4E5') if n['tone']=='warn' else LIGHT)
        c.setStrokeColor(colors.HexColor('#D8AB72') if n['tone']=='warn' else colors.HexColor('#C5D7E1'))
        c.roundRect(nx,ny,n['w'],n['h'],7,fill=1,stroke=1)
        title=ParagraphStyle('nt',fontName='Body-Bold',fontSize=11.1*font_scale,leading=13*font_scale,textColor=NAVY)
        body=ParagraphStyle('nb',fontName='Body',fontSize=9.7*font_scale,leading=13*font_scale,textColor=INK)
        top=para(c,escape(n['title']),nx+11,ny+n['h']-10,n['w']-22,title)-5
        bottom=para(c,escape(n['body']).replace('\n','<br/>'),nx+11,top,n['w']-22,body)
        if bottom<ny+5:raise RuntimeError('Diagram node overflow '+d['id']+':'+n['id'])
    c.restoreState()

def slide_diagram(id):
    layouts={
    'D1':[
        ('VS Code extension','Trusted workspace\nChat and source navigation'),
        ('Local Python API','FastAPI + session token\nRetrieval and validation'),
        ('Repository knowledge','SQLite / FTS / graph\nFAISS vectors; snapshots'),
        ('JS/TS checker','Node subprocess\nStatic reference bindings'),
        ('Local Ollama','Qwen 9B default\nSource-linked generation'),
        ('Saved source files','Hashes, lines and paths\nWatch + reconcile')],
    'D2':[
        ('Observe repository','Saved files + hashes\nIgnore and size rules'),
        ('Stage generation','Reuse compatible data\nFind changed/deleted files'),
        ('Build representations','Chunks -> vectors + FTS\nJS/TS bindings -> graph'),
        ('Pin for readers','One consistent generation\nRecheck current source'),
        ('Publish atomically','Switch active pointer\nProtect in-use generations'),
        ('Validate together','Audit metadata and vectors\nReject source changes')],
    'D3':[
        ('Question + context','Resolve target and scope\nClarify ambiguity'),
        ('Retrieve current code','Exact + keyword + semantic\nSupported graph relations'),
        ('Verify evidence','Source hashes and ranges\nRedact; reject stale state'),
        ('Final answer','Citations and limitations\nOr explicit evidence fallback'),
        ('Validate + recheck','Claim/quote checks\nFinal source freshness'),
        ('Choose answer path','Deterministic / exact cache\nOr local generated claims')],
    }
    positions=[(15,15),(310,15),(605,15),(15,165),(310,165),(605,165)]
    nodes=[node(str(i),x,y,title,body,h=92) for i,((x,y),(title,body)) in enumerate(zip(positions,layouts[id]))]
    if id=='D1':
        edges=[edge('0','1'),edge('1','2'),edge('1','4','b','t'),edge('1','3','b','t',via=[(427,135),(132,135)]),edge('2','5','b','t')]
    else:edges=[edge('0','1'),edge('1','2'),edge('2','5','b','t'),edge('5','4','l','r'),edge('4','3','l','r')]
    return dict(id=id,nodes=nodes,edges=edges,height=275,font_scale=1.22)

def atlas():
    c=canvas.Canvas(str(OUT/'03_connection_atlas.pdf'),pagesize=(960,620))
    c.setTitle('CodeMind - Connection atlas')
    for i,d in enumerate(DIAGRAMS,1):
        c.setFillColor(NAVY);c.rect(0,608,960,12,fill=1,stroke=0)
        c.setFont('Body-Bold',10);c.setFillColor(TEAL);c.drawString(40,581,d['id']+' / CONNECTION ATLAS')
        c.setFont('Body-Bold',24);c.setFillColor(NAVY);c.drawString(40,548,d['title'])
        c.setFont('Body',11);c.setFillColor(GRAY);c.drawString(40,527,d['subtitle'])
        draw_diagram(c,d,40,114,880,400)
        y=100
        for note in d['notes']:y=para(c,'&#8226; '+escape(note),42,y,876,ParagraphStyle('note',parent=STYLES['source'],fontSize=9,leading=12))-4
        para(c,escape(d['source']),42,50,876,STYLES['source'])
        c.setFont('Body',8);c.setFillColor(GRAY);c.drawString(42,18,'CODEMIND / 04 DEC 2026 / SYSTEM-LEVEL FLOWS');c.drawRightString(918,18,f'{i:02}/{len(DIAGRAMS):02}')
        c.bookmarkPage(d['id']);c.addOutlineEntry(d['id']+' '+d['title'],d['id'],0,False);c.showPage()
    c.save()

def slides():
    c=canvas.Canvas(str(OUT/'01_board_presentation.pdf'),pagesize=(960,540))
    c.setTitle('CodeMind - Board presentation')
    for i,s in enumerate(SLIDES,1):
        c.setFillColor(NAVY);c.rect(0,0,960,540,fill=1,stroke=0)
        c.setFillColor(TEAL);c.rect(0,526,960,14,fill=1,stroke=0)
        c.setFont('Body-Bold',10);c.setFillColor(colors.HexColor('#6DDADE'));c.drawString(44,496,s['tag'])
        title_style=ParagraphStyle('st',fontName='Body-Bold',fontSize=32,leading=38,textColor=WHITE)
        y=para(c,escape(s['title']),44,473,872,title_style)-10
        y=para(c,escape(s['subtitle']),44,y,872,ParagraphStyle('ss',fontName='Body',fontSize=16,leading=21,textColor=colors.HexColor('#BDD1DE')))-22
        if 'diagram' in s:
            c.setFillColor(WHITE);c.roundRect(38,65,884,326,8,fill=1,stroke=0)
            draw_diagram(c,slide_diagram(s['diagram']),49,78,862,300)
        else:
            for point in s['points']:
                c.setFillColor(colors.HexColor('#63CDD0'));c.circle(50,y-10,3,fill=1,stroke=0)
                y=para(c,escape(subst(point)),66,y,828,ParagraphStyle('sb',fontName='Body',fontSize=19,leading=27,textColor=WHITE))-20
            if y<108:raise RuntimeError('Slide overflow '+str(i))
        c.setFont('Body',9);c.setFillColor(colors.HexColor('#A9C1D0'));c.drawString(44,27,'CODEMIND / BOARD REVIEW / 04 DEC 2026');c.drawRightString(916,27,f'{i:02} / {len(SLIDES):02}')
        c.bookmarkPage(f's{i}');c.addOutlineEntry(s['title'],f's{i}',0,False);c.showPage()
    c.save()

def presenter_notes():
    pages=[]
    for start in range(0,len(SLIDES),3):
        blocks=[]
        for i,s in enumerate(SLIDES[start:start+3],start+1):
            blocks.extend([H(f'Slide {i:02}: '+s['title']),P('<b>Main message:</b> '+escape(s['subtitle'])),P('<b>Speaker direction and time:</b> '+escape(s['cue']))])
            if i<len(SLIDES):blocks.append(P('<b>Transition:</b> '+escape(SLIDES[i]['title'])+'.'))
        pages.append(dict(title='Presentation flow and speaker notes',label=f'PRESENTER ONLY / {start+1:02}-{min(start+3,len(SLIDES)):02}',blocks=blocks,source='Approximate presentation: 21-22 minutes including a five-minute demo, then Q&A. Slides are audience-facing; these directions are for rehearsal. Detailed support is in the master pack.'))
    document('01_presenter_notes.pdf',pages,'Presenter notes')

def frontmatter(contents):
    c=canvas.Canvas(str(TMP/'frontmatter.pdf'),pagesize=(595.28,841.89))
    c.setFillColor(NAVY);c.rect(0,0,595.28,841.89,fill=1,stroke=0)
    c.setFillColor(TEAL);c.rect(45,690,63,7,fill=1,stroke=0)
    para(c,'CODEMIND',45,659,500,ParagraphStyle('cover',fontName='Body-Bold',fontSize=42,leading=50,textColor=WHITE))
    para(c,'Board preparation<br/>and technical defense',45,588,500,ParagraphStyle('cover2',fontName='Body-Bold',fontSize=27,leading=35,textColor=WHITE))
    para(c,'An evidence-led briefing for technically strong<br/>external business reviewers',45,475,500,ParagraphStyle('cover3',fontName='Body',fontSize=16,leading=24,textColor=colors.HexColor('#BFD2DF')))
    y=362
    for t in ['13 technical reference sheets + 7 connection diagrams','48 technical questions + 24 business questions','Business strategy, pilot gates and economics worksheet','12 researched competitors with 19 primary-source links']:
        y=para(c,'&#8226; '+t,48,y,499,ParagraphStyle('cvb',fontName='Body',fontSize=13,leading=20,textColor=WHITE))-13
    para(c,'4 DECEMBER 2026<br/>Working tree reviewed at baseline 886d3cf, including existing edits.<br/>Implemented facts, historical evidence and proposals are labelled separately.',45,135,500,ParagraphStyle('cvf',fontName='Body',fontSize=10,leading=16,textColor=colors.HexColor('#BFD2DF')))
    c.showPage()
    blocks=[P('Use the separate 14-slide presentation for the meeting. This master pack is the detailed preparation and reference document. A full technical walk-through plus five-minute demo is approximately 22 minutes, before Q&A.'),
            T(['Section','PDF page in this master','Purpose'],contents,[230,80,193]),
            H('Suggested preparation order'),
            B('First: rehearse the opening, capability boundary, answer flow and reliability limitation. These establish credibility before detailed stack discussion.'),
            B('Next: draw D1, D2 and D3 from memory, then explain one failure path and one source-freshness race.'),
            B('Then: answer technical questions T17-T24 and business questions B05-B12 aloud. They cover the most likely trust and differentiation challenges.'),
            B('Finally: rehearse the exact installed-build demo and the board ask. Use the remaining sheets as a deeper question bank.'),
            H('How to read the evidence'),
            P('<b>Source-inspected</b> means visible in current files. <b>Fresh test</b> means executed during this task. <b>Recorded measurement</b> means a project report inspected now, not a new live-model run. <b>Proposed</b> means a recommendation or business assumption. Vendor feature statements are attributed to primary sources.'),
            P('<b>Earlier-in-task checks:</b> 598 Python tests and 51 extension offline tests passed. Later concurrent answer changes are inspected only (TECH 13). No new live-model, editor-host, clean-machine, competitor or customer study is claimed.')]
    render_page(c,dict(title='How to use this pack',label='READ FIRST',blocks=blocks,source='Separate deck: 01_board_presentation.pdf. Editable content, diagrams, logs and source-hash manifest are included in the complete bundle.'),2,2,'Guide')
    c.save()

def evidence():
    dest=OUT/'evidence';dest.mkdir(exist_ok=True)
    for name in ['backend-regression.log','extension-regression.log']:
        shutil.copyfile(TMP/name,dest/name)
    paths=['README.md','TESTING.md','requirements.txt','extension/package.json','extension/src/extension.ts','extension/src/serverManager.ts','extension/src/sourceNavigation.ts','ai-engine/api.py','ai-engine/config.py','ai-engine/answers.py','ai-engine/answer_runtime.py','ai-engine/hybrid_api.py','ai-engine/indexer.py','knowledge_base/chunking.py','knowledge_base/parser.py','knowledge_base/graph.py','knowledge_base/semantic_resolver.cjs','knowledge_base/retrieval.py','knowledge_base/scanner.py','knowledge_base/semantic.py','knowledge_base/storage.py','knowledge_base/synchronization.py','knowledge_base/vector_store.py','knowledge_base/cache.py','knowledge_base/conversation_memory.py','query_system/orchestration.py','query_system/executor.py','query_system/evidence_aggregation.py','query_system/graph_rag.py','query_system/generation_safety.py','query_system/local_ollama.py','query_system/local_model_policy.py','ANSWER_RELIABILITY_RESULTS.md','LOCAL_ANSWER_LATENCY_RESULTS.md','start_codemind.py','ai-engine/answer_spans.py','ai-engine/verified_branches.py','ai-engine/answer_runtime.py','ai-engine/tests/test_answer_spans.py','ai-engine/tests/test_verified_branches.py']
    registry=[dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest(),lines=len((ROOT/p).read_text().splitlines())) for p in dict.fromkeys(paths)]
    (dest/'source_manifest.json').write_text(json.dumps(dict(review_date='2026-12-04',baseline_commit='886d3cf',scope='Reviewed working tree including concurrent answer changes; manifest capture is later than the recorded regression run and is not test attestation for these hashes',files=registry),indent=2))
    (dest/'web_sources.json').write_text(json.dumps([dict(id=i,title=t,url=u,access_date='2026-12-04') for i,t,u in WEB],indent=2))
    (HERE/'editable_content.json').write_text(json.dumps(dict(technical=TECH,technical_questions=QA,business=BUSINESS,competitors=COMPETITORS,slides=SLIDES,diagrams=DIAGRAMS),indent=2))

def main():
    evidence()
    document('02_technical_reference.pdf',TECH,'Technical reference')
    document('04_technical_questions.pdf',QA,'Technical Q&A')
    document('05_business_strategy_and_questions.pdf',BUSINESS,'Business strategy / Q&A')
    document('06_competitor_research.pdf',COMPETITORS,'Competitive research')
    atlas();slides();presenter_notes()
    sections=[('02_technical_reference.pdf','Technical reference','Stack, flow, boundaries and validation'),('03_connection_atlas.pdf','Connection atlas','Seven architecture and state-flow diagrams'),('04_technical_questions.pdf','Technical question bank','48 questions with answers and evidence'),('05_business_strategy_and_questions.pdf','Business strategy and Q&A','Market hypothesis, barriers, future, 24 Q&As'),('06_competitor_research.pdf','Competitive research','Twelve alternatives and primary-source register')]
    start=3;contents=[]
    for f,title,purpose in sections:
        count=len(PdfReader(OUT/f).pages);contents.append([title,str(start),purpose]);start+=count
    frontmatter(contents)
    writer=PdfWriter();writer.append(str(TMP/'frontmatter.pdf'),import_outline=False)
    start=2
    for f,title,purpose in sections:
        reader=PdfReader(OUT/f);writer.append(reader,import_outline=False);writer.add_outline_item(title,start);start+=len(reader.pages)
    writer.add_metadata({'/Title':'CodeMind Board Preparation Master','/Author':'CodeMind project preparation','/Subject':'Technical reference, architecture, technical and business Q&A, competitor research; 4 December 2026'})
    with open(OUT/'CodeMind_Board_Preparation_Master.pdf','wb') as h:writer.write(h)
    (OUT/'Preparation_Readme.txt').write_text('CodeMind board preparation - 4 December 2026\n\nStart with 01_board_presentation.pdf, a 14-slide audience-facing landscape deck. Presenter directions are in 01_presenter_notes.pdf.\nCodeMind_Board_Preparation_Master.pdf combines all detailed preparation sheets.\nIndividual PDFs 02-06 are also supplied.\n\nEditable content: source/pack_content.py and source/editable_content.json.\nEditable vector diagrams and rendering: source/build_pack.py.\nRebuild: run build_pack.py using Python with reportlab and pypdf; font paths point to macOS Arial.\nEvidence: source_manifest.json identifies reviewed files by hash; regression logs precede the final concurrent answer edits, which were inspected only.\nHistorical real-model timings are labelled in the PDFs and were not rerun here.\nNo application source was modified for this task.\nThe current installed editor/backend build was not qualified by this task.\n')
    print(json.dumps({p.name:len(PdfReader(p).pages) for p in sorted(OUT.glob('*.pdf'))},indent=2))

if __name__=='__main__':main()
