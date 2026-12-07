import json,re
from pathlib import Path
DOCS=json.loads(Path(__file__).with_name('runbooks.json').read_text())
def terms(s): return set(re.findall(r'[a-z]{3,}',s.lower()))
def retrieve(question):
    q=terms(question)
    ranked=sorted(((len(q & terms(d['text'])),d) for d in DOCS),key=lambda x:-x[0])
    return [d for score,d in ranked if score>0][:2]
def context(question):
    docs=retrieve(question)
    return {'status':'evidence_found' if docs else 'insufficient_evidence','sources':docs}
if __name__=='__main__':
    import sys
    print(json.dumps(context(' '.join(sys.argv[1:])),indent=2))
