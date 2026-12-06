"""Validate the canonical catalog and regenerate audience/topic index pages and CSV."""
import argparse,csv,io,json,re,sys
from collections import Counter
from datetime import date
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'/'sources.json'; WIKI=ROOT/'wiki'
records=json.loads(DATA.read_text(encoding='utf-8'))
AUD={'researchers':'Researchers','patients':'Patients','doctors':'Doctors'}
TOPICS={'Classification and terminology':'Classification','Genetics and mechanisms':'Genetics-and-Mechanisms','Clinical references':'Clinical-References','Epidemiology and lived experience':'Epidemiology-and-Lived-Experience','Associated conditions':'Associated-Conditions','Rehabilitation and symptom research':'Rehabilitation-and-Symptom-Research','Interventions and safety':'Interventions-and-Safety'}
required={'id','title','year','design','topic','scope','audiences','relevance','relevance_rationale','quality','review_status','integrity_status','source_url','flags','context','indexed_on','reviewed_on','reviewers','assessment','related_ids','integrity_checked_on','integrity_links'}
ids={r['id'] for r in records}; urls=set()
assert len(ids)==len(records),'Duplicate record IDs'
for r in records:
    assert set(r)==required,(r['id'],'fields mismatch')
    assert re.fullmatch(r'EDS-\d{3,}',r['id'])
    assert r['source_url'].startswith('https://') and r['source_url'] not in urls
    urls.add(r['source_url'])
    assert r['topic'] in TOPICS and set(r['audiences'])<=set(AUD) and r['audiences']
    assert type(r['relevance']) is int and 0<=r['relevance']<=5
    assert r['quality'] in ('A','B','C','D','E','U','N/A')
    assert r['review_status'] in ('indexed_only','under_review','reviewed')
    assert r['integrity_status'] in ('not_checked','no_notice_found','corrected','expression_of_concern','retracted','withdrawn')
    if r['integrity_status']=='not_checked':
        assert not r['integrity_checked_on'] and not r['integrity_links']
    else:
        date.fromisoformat(r['integrity_checked_on'])
        assert r['integrity_links'] and all(isinstance(x,str) and x.startswith('https://') for x in r['integrity_links'])
    assert r['id'] not in r['related_ids'] and set(r['related_ids'])<=ids
    date.fromisoformat(r['indexed_on'])
    if r['review_status']=='reviewed':
        assert r['reviewed_on'] and len(set(r['reviewers']))>=2 and isinstance(r['assessment'],dict)
        date.fromisoformat(r['reviewed_on'])
        assert {'claim','method','rationale','limitations','conflicts','integrity_links','integrity_checked_on'}<=set(r['assessment'])
        date.fromisoformat(r['assessment']['integrity_checked_on'])
        assert r['integrity_status']!='not_checked'
        if r['integrity_status'] not in ('not_checked','no_notice_found'):
            assert r['assessment']['integrity_links'] and all(x.startswith('https://') for x in r['assessment']['integrity_links'])
    else: assert r['quality'] in ('U','N/A') and not r['reviewed_on']
    if r['integrity_status'] in ('retracted','withdrawn'): assert r['quality'] in ('E','U','N/A')
assert records

def esc(x):return str(x).replace('|','\\|').replace('\n',' ')
def row(r):
    status='; '.join(r['flags']) or 'No annotation'
    return f"| [{r['id']}](Research-Library#{r['id'].lower()}) | [{esc(r['title'])}]({r['source_url']}) | {r['year'] or 'Undated'} | {esc(r['design'])} | {esc(r['scope'])} | R{r['relevance']} / {r['quality']} | {esc(r['integrity_status'].replace('_',' '))} | {esc(status)} |"
def table(rs):
    return '\n'.join(['| ID | Source | Year | Type | Scope | Relevance / quality | Integrity status | Context flags |','|---|---|---:|---|---|---|---|---|']+[row(r) for r in rs])
def intro(title):return f'# {title}\n\n[Home](Home) · [Research library](Research-Library) · [Rating guide](Evidence-Ratings) · [Source concerns](Source-Concerns)\n\n> Generated from the catalog. Indexing is not endorsement. R is topic relevance; U is unassessed; N/A is not an empirical appraisal. Seed records have not undergone independent full-text appraisal or comprehensive integrity checks. Read the original.\n\n'
def sections(rs):
    return '\n\n'.join('## '+topic+'\n\n'+table([r for r in rs if r['topic']==topic]) for topic in TOPICS if any(r['topic']==topic for r in rs))
outputs={}
for a,label in AUD.items():
    pre={'researchers':'Use these sources to identify literature, compare populations and methods, and develop testable questions. Follow [Research Methods](Research-Methods) and [Databases and Data](Databases-and-Data).', 'patients':'Start with accessible resources and the [Reading Research](Reading-Research) guide. Use sources for education and conversations with a qualified clinician, not self-diagnosis or decisions to change care. Research papers can be technical; inclusion does not mean a finding applies to you. To connect with others and continue your own research, see [Community and Support](Community-and-Support).', 'doctors':'Index of clinical references and studies for professional reading. Verify the latest guidance, subtype, population and jurisdiction; this is not a clinical decision support system. See [Classification Updates](Classification-Updates).'}[a]
    outputs[WIKI/f'For-{label}.md']=intro('For '+label)+pre+'\n\n'+sections([r for r in records if a in r['audiences']])+'\n'
for topic,slug in TOPICS.items():
    context={
    'Classification and terminology':'Compare definitions and dates. Read [Classification Updates](Classification-Updates) before applying terminology to historical cohorts.',
    'Genetics and mechanisms':'Separate pathogenic variants established for a defined disorder from exploratory associations, model results and variants of uncertain significance. Never offer genetic interpretation.',
    'Clinical references':'Reference materials are dated and may lag newer classification updates. Use primary guidance for clinical decisions.',
    'Epidemiology and lived experience':'Check recruitment, denominator, coding era, geography, selection and recall. Lived experience matters independently of causal inference.',
    'Associated conditions':'A research topic is not a confirmed association; co-occurrence is not causation. Keep distinct definitions, controls and direction of sampling. Do not assume a universal EDS/POTS/MCAS triad.',
    'Rehabilitation and symptom research':'Examine intervention content, population, comparator, harms, duration and outcome. This page does not recommend an exercise or treatment plan.',
    'Interventions and safety':'High-stakes topics require clinician review and subtype-specific sources. No dosing, surgical eligibility, procedure instructions or personalized advice.'}[topic]
    outputs[WIKI/f'{slug}.md']=intro(topic)+context+'\n\n'+table([r for r in records if r['topic']==topic])+'\n'
lib=intro('Research Library')+f'**{len(records)} indexed sources.** Browse by audience or topic. Record IDs are stable; titles are concise bibliographic labels, not necessarily exact titles. Dates are publication/update years when known.\n\n'+sections(records)+'\n\n# Source records\n\n'
for r in records:
    lib+=f"## {r['id']}\n\n**[{r['title']}]({r['source_url']})** ({r['year'] or 'undated'})\n\n- **Design / scope:** {r['design']} / {r['scope']}\n- **Relevance:** R{r['relevance']} — {r['relevance_rationale']}\n- **Quality / review:** {r['quality']} / {r['review_status'].replace('_',' ')}\n- **Publication integrity:** {r['integrity_status'].replace('_',' ')}\n- **Indexed:** {r['indexed_on']}\n- **Context:** {r['context']}\n- **Flags:** {'; '.join(r['flags']) or 'None entered'}\n- **Related reading:** {', '.join(f'[{i}](#{i.lower()})' for i in r['related_ids']) or 'None yet'}\n"
    if r['integrity_checked_on']:
        lib+=f"- **Integrity checked:** {r['integrity_checked_on']} — "+', '.join(f'[Notice/check {i+1}]({u})' for i,u in enumerate(r['integrity_links']))+'\n'
    if r['assessment']:
        lib+='- **Reviewed:** '+str(r['reviewed_on'])+' by '+', '.join(r['reviewers'])+'\n'+''.join(f'  - **{k}:** {v}\n' for k,v in r['assessment'].items())
    lib+='\n'
outputs[WIKI/'Research-Library.md']=lib
# Publish counts of catalog entries, not scientific findings or disease prevalence.
counts=Counter(r['topic'] for r in records)
coverage=intro('Catalog Coverage')+'This is a bibliographic inventory, not an estimate of research prevalence, study quality, or disease frequency. One primary topic per record.\n\n![Bar chart of indexed records by primary topic](images/catalog-coverage.png)\n\n| Topic | Indexed records |\n|---|---:|\n'+''.join(f'| [{t}]({slug}) | {counts[t]} |\n' for t,slug in TOPICS.items())+'\n| Review state | Records |\n|---|---:|\n'+''.join(f'| {s.replace("_"," ")} | {sum(r["review_status"]==s for r in records)} |\n' for s in ['indexed_only','under_review','reviewed'])+'\nThe initial set is a convenience sample, not a systematic literature review.\n'
outputs[WIKI/'Catalog-Coverage.md']=coverage
buf=io.StringIO(newline=''); writer=csv.DictWriter(buf,fieldnames=list(records[0]));writer.writeheader()
for r in records:writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in r.items()})
outputs[ROOT/'data'/'sources.csv']=buf.getvalue()
parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
failed=[]
for p,content in outputs.items():
    if args.check:
        if not p.exists() or p.read_text(encoding='utf-8')!=content.replace('\r\n','\n'): failed.append(str(p.relative_to(ROOT)))
    else:p.write_text(content,encoding='utf-8',newline='\n')
if failed:sys.exit('Regenerate these files with python tools/build.py: '+', '.join(failed))
print(f'Validated {len(records)} records; {len(outputs)} generated outputs.')
