"""Generate original accessible diagrams and catalog inventory chart. Requires Pillow."""
import json
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'wiki' / 'images'; OUT.mkdir(exist_ok=True)
records = json.loads((ROOT/'data'/'sources.json').read_text(encoding='utf-8'))
BG='#f8fafc'; INK='#172b40'; MUTED='#4c6072'; LINE='#bdcbd5'; BLUE='#315c85'; PURPLE='#644783'; TEAL='#226c63'
# Pillow default scalable font for portability (Pillow >= 10.1).
def font(size): return ImageFont.load_default(size=size)
def text(d, xy, s, size=24, fill=INK, anchor='la'):
    d.text(xy,s,font=font(size),fill=fill,anchor=anchor)
def block(d, box, heading, caption, color=BLUE):
    d.rounded_rectangle(box,radius=16,fill='white',outline=color,width=3)
    x=(box[0]+box[2])//2; y=(box[1]+box[3])//2
    text(d,(x,y-15),heading,27,color,'mm'); text(d,(x,y+17),caption,19,MUTED,'mm')
def line(d, pts): d.line(pts,fill=LINE,width=4)
def save(im,name):im.save(OUT/name,optimize=True)
# Hub architecture
im=Image.new('RGB',(1200,650),BG);d=ImageDraw.Draw(im)
text(d,(48,32),'One library, three entry points',39);text(d,(48,85),'Audience-specific navigation, shared evidence records',24,MUTED)
block(d,(380,146,820,239),'Awesome EDS','GitHub repository + Wiki')
line(d,[(600,239),(600,270),(210,270),(210,308)]);line(d,[(600,270),(990,270),(990,308)]);line(d,[(600,270),(600,308)])
for x,h,c,co in [(210,'Researchers','Methods, papers, data',BLUE),(600,'Patients','Education, research literacy',PURPLE),(990,'Doctors','Clinical references',TEAL)]:block(d,(x-172,308,x+172,402),h,c,co)
for x in [210,600,990]:line(d,[(x,402),(x,437),(600,437),(600,473)])
block(d,(210,473,990,570),'Shared evidence catalog','One record per source, linked methods, context and corrections')
text(d,(600,610),'Independent review  /  Ethics  /  Version history  /  No diagnosis',23,MUTED,'mm')
save(im,'hub-architecture.png')
# Review workflow
im=Image.new('RGB',(1200,810),BG);d=ImageDraw.Draw(im)
text(d,(48,35),'How sources enter the library',40);text(d,(48,88),'Metadata indexing is not scientific endorsement.',24,MUTED)
items=[('1. Submit source','Public citation, version, scope'),('2. Verify metadata','Check duplicates, dates, notices and privacy'),('3. Index as unassessed','U for empirical work; N/A for non-empirical'),('4. Independent appraisal','Two reviewers; clinician for clinical interpretation'),('5. Publish reviewed update','Document claim, rationale, conflicts and corrections')]
for i,(h,c) in enumerate(items):
    y=145+i*115;block(d,(100,y,1100,y+90),h,c,BLUE if i<3 else TEAL)
    if i<4:line(d,[(600,y+90),(600,y+115)])
text(d,(600,762),'Unresolved disagreement: retain U and document why.',24,MUTED,'mm')
save(im,'review-workflow.png')
# Coverage chart
counts=Counter(r['topic'] for r in records); topics=['Classification and terminology','Genetics and mechanisms','Clinical references','Epidemiology and lived experience','Associated conditions','Rehabilitation and symptom research','Interventions and safety']
im=Image.new('RGB',(1200,690),BG);d=ImageDraw.Draw(im)
text(d,(45,28),f'Catalog coverage: {len(records)} indexed sources',38);text(d,(45,80),'One primary topic per record; not disease prevalence or evidence quality.',23,MUTED)
maxn=max(counts.values(),default=1); start=530; span=570
for i,t in enumerate(topics):
    y=150+i*64; n=counts[t];text(d,(45,y+15),t,23,INK,'lm');d.rounded_rectangle((start,y,start+max(1,int(span*n/maxn)),y+30),radius=6,fill=BLUE);text(d,(start+int(span*n/maxn)+12,y+15),str(n),23,INK,'lm')
text(d,(45,640),f'Indexed only: {sum(r["review_status"]=="indexed_only" for r in records)}   |   Under review: {sum(r["review_status"]=="under_review" for r in records)}   |   Reviewed: {sum(r["review_status"]=="reviewed" for r in records)}',23,MUTED)
save(im,'catalog-coverage.png')
print('Rendered three original PNG diagrams.')
