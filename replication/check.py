# SPDX-License-Identifier: MIT
# MIT License
#
# Copyright (c) 2026 dinastand
#
# Permission is hereby granted, free of charge, to any person obtaining a
# copy of this software and associated documentation files (the
# "Software"), to deal in the Software without restriction, including
# without limitation the rights to use, copy, modify, merge, publish,
# distribute, sublicense, and/or sell copies of the Software, and to permit
# persons to whom the Software is furnished to do so, subject to the
# following conditions:
#
# The above copyright notice and this permission notice shall be included
# in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
# OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN
# NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
# DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
# OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE
# USE OR OTHER DEALINGS IN THE SOFTWARE.
"""Recompute selected AFF_MRT R2 manuscript results from the accompanying extracts.
No network, service calls, experiment imports or re-execution. Python 3.10+.
"""
from pathlib import Path
from fractions import Fraction
from collections import Counter, defaultdict
from itertools import product
import json, csv, hashlib
if not __debug__:
    raise SystemExit("Run without -O (assertions required).")
here = Path(__file__).resolve().parent
def sha(b):
    return hashlib.sha256(b).hexdigest()
def data(tag):
    return json.loads((here/'data'/(tag+'.json')).read_bytes())
def pack(v):
    return json.dumps(v,ensure_ascii=False,separators=(',',':')).encode()
# Validate each manifest against fixed names before opening any member.
def verify_list(manifest, names):
    listed = {}
    for line in (here/manifest).read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        assert name in names and name not in listed, (manifest, name)
        listed[name] = digest
    assert set(listed) == set(names), manifest
    for name, digest in listed.items():
        assert sha((here/name).read_bytes()) == digest, "Checksum mismatch: " + name
    return listed

pdf = "AFF_MRT_Technical_Report_R2.pdf"
check_names = ["check.py","README.md","data.sha256","MANUSCRIPT.sha256",
               "results.txt",pdf,pdf[:-3]+"md"]
main_list = verify_list("SHA256SUMS",check_names)
assert verify_list("MANUSCRIPT.sha256",[pdf])[pdf] == main_list[pdf]
data_names = ["D10.json","D11.csv","D16.json","D17.json","boundary.json",
              "flow.json","recovery.json","new_id.json","X04.json"]
verify_list("data.sha256",["data/"+x for x in data_names])
print("R2 PDF, companion files and 9 data files verified.")

pairs=Counter(map(tuple,data('D10').values()))
assert pairs=={('reject','accept'):15,('reject','exception'):22,('reject','reject'):22,('accept','accept'):11}
print('D10',dict(pairs))
with (here/'data/D11.csv').open(newline='',encoding='ascii') as f:
    rows=list(csv.DictReader(f))
universe={''.join(w) for n in range(1,6) for w in product('RSUrsu',repeat=n)}
assert len(rows)==len(universe)==9330 and {r['word'] for r in rows}==universe
assert sum(r['stop_step']=='0' for r in rows)==18
assert sum(r["stop_step"]=="1" for r in rows)==6220
print("D11 words",len(rows),"no stop",18,"stop on first operation",6220)
expected=[[44,280,280,280,40],[14,1120,1120,1120,16],[0,0,1380,1380,12],
          [44,82,82,140,20],[0,0,0,0,0],[26,98,98,732,12],[0,3068,3068,6386,1142]]
for i,exp in enumerate(expected,1):
    name='M'+str(i)
    assert all(r[name] in ('0000','0001','0011','0111','1111') for r in rows)
    sets=[{r['word'] for r in rows if r[name][k]=='1'} for k in range(4)]
    hit=sets[3]
    roots={w for w in hit if not any(w[:j] in hit for j in range(1,len(w)))}
    assert {w for w in universe if any(w[:j] in roots for j in range(1,len(w)+1))}==hit
    counts=[len(x) for x in sets]+[len(roots)]
    assert counts==exp
    print(name,'O0 O1 O2 O3 roots',*counts)
    if i==3:
        assert hit=={r['word'] for r in rows if int(r['issues'])}
        assert sum(r['word'] in hit and r['stop_step']=='0' for r in rows)==14
        assert Counter(map(len,roots))=={2:4,3:8}
        assert Counter(map(len,hit))=={2:4,3:32,4:192,5:1152}
        print('M3 roots',sorted(roots,key=lambda w:(len(w),w)))
x=data('D16')
assert x['node_clock']==[2**53]*2 and x['python']['status']=='OK'
assert x['node']==x['first_action'] and x['node']['status']=='HOLD/TIME'
def number(s):
    exp=int((s.lower().split('e')+['0'])[1])
    return None if len(s)>128 or abs(exp)>999 else Fraction(s)
cases=data('D17')
assert cases['X03']['sha256']==x['sha256']
for tag,t,d,l,i,reason in data('boundary'):
    t,d,l,i=map(number,(t,d,l,i))
    out=('FORMAT' if None in (t,d) else 'TIME' if t>=d else 'GATE'
         if l!=20 or i is None or i.denominator!=1 or not 0<=i<20 else 'OK')
    assert out==reason and cases[tag]['target']['status']==('OK' if out=='OK' else 'HOLD/'+out)
assert len(data('boundary')) == len({a[0] for a in data('boundary')}) == 20
assert {a[0] for a in data('boundary')} == {k for k,v in cases.items() if v["family"]=="new"}
groups=defaultdict(list)
for k,v in cases.items():
    assert v['py']==v['js']==v['target']
    groups[v['sha256']].append(k)
assert len(cases)==218 and len(groups)==210
for fam in ['new','d10','fault','word']:
    part=[v for v in cases.values() if v['family']==fam]
    print(fam,len(part),len({v['sha256'] for v in part}),dict(Counter(v['target']['status'] for v in part)))
assert {frozenset(g) for g in groups.values() if len(g)>1} == {
    frozenset(["limit.00","index.00","allowed.00","authority.00","now.00","deadline.00","RS"]),
    frozenset(["F03","RRR"]),frozenset(["F04","RUR"])}
assert [(len(vs),len(set(vs))) for vs in
        [[v["sha256"] for v in cases.values() if v["family"]==f]
         for f in ("new","d10","fault","word")]] == [(20,20),(70,65),(8,8),(120,120)]
print("D17 total, sum within families, distinct",len(cases),213,len(groups))
print('D17 repeated digests' ,[g for g in groups.values() if len(g)>1])
flow=data('flow')
assert len(flow['order'])==len(flow['calls'])==20 and flow['anchor'][0]==60
assert len(flow['ranges'])==6 and len(flow['decisions'])==3
assert len(flow['finals'])==3 and len(set(flow['finals'].values()))==1
for slot,body in flow['finals'].items():
    assert flow['frames'][slot]['stored']==body
for j,(i,dest,h) in enumerate(flow['calls']):
    ev=flow['frames'][dest]
    assert i==j and dest==flow['order'][j]==ev['slot'] and sha(pack(ev))==h
    assert flow['checks'][j]==['EXACT','ALLOW','OK','OK']
    for src,body in zip(ev['inputs'],ev['received'],strict=True):
        parent=src.split('>')[0]
        assert flow['order'].index(parent)<i
        b=bytes.fromhex(flow['frames'][parent]['stored'])
        if '>' in src:
            a,z=flow['ranges'][src]
            b=b[a:z]
            assert b.startswith((src+' ').encode()) and b.endswith(b'\n')
        assert b.hex()==body
assert flow["order"] == ("S-DRAFT D-01 D-03 D-02 S-REVIEW S-FINAL M-01-R E-01-R "
                         "E-02-R M-02-R M-03-R E-03-R E-02-V M-02-V E-01-V M-01-V "
                         "M-03-V E-03-V E-I M-I").split()
assert flow["reason"]=="COMPLETE" and set(flow["finals"])=={"S-FINAL","E-I","M-I"}
assert flow["decisions"] == [["L1","M-02-R>01","ADD","B",2],["L2","D-01","KEEP","A",1],
                            ["L3","M-03-R>01","REJECT","A",1]]
bad=flow['bad']
assert {k:r["reason"] for k,r in bad.items()} == {
    "transport":"HOLD/RAW","scope":"HOLD/SCOPE","unsealed":"HOLD/GATE",
    "time":"HOLD/TIME","auth":"HOLD/AUTH","misdirect":"HOLD/TARGET",
    "content":"HOLD/CONTENT","wrongAnchor":"HOLD/ANCHOR","wrongIndex":"HOLD/INDEX"}
assert bad["misdirect"]["target"] == flow["order"][14]
assert len(bad)==9
for k,v in bad.items():
    assert v['step']==16 and v['calls']==v['spent']==15 and v['records']==45
    assert v['checks'][-1]==v['reason'] and v['reason'].startswith('HOLD/')
late={k for k,v in bad.items() if v['checks'][:3]==['EXACT','ALLOW','OK']}
assert late=={'content','misdirect','wrongIndex'}
assert flow['ranges']['M-02-R>01']==[16,57] and flow['ranges']['M-02-R>03']==[57,80]
assert bad['content']['event']['inputs']==flow['frames']['M-01-V']['inputs']
assert bad['content']['event']['received'][1]==flow['frames']['M-03-V']['received'][2]
frame = bytes.fromhex(flow["frames"]["M-02-R"]["stored"])
assert frame[16:57].hex() == flow["frames"]["M-01-V"]["received"][1]
assert frame[57:80].hex() == bad["content"]["event"]["received"][1]
assert frame[16:57] != frame[57:80]
print("D18 clean calls",len(flow["calls"]),"fault cases",len(bad))
print('D18 first rejection at schedule or event comparison' ,sorted(late))
boots=Counter()
expected_cuts = {"cold":("idle",15,15),"reserved":("held",15,15),
    "intent_open":("held",15,15),"intent_closed":("intent",16,15),
    "sent":("intent",16,16),"ack_open":("intent",16,16),"ack_closed":("done",16,16)}
assert set(data("recovery"))==set(expected_cuts)
for cut,v in data('recovery').items():
    assert (v["last"],v["spent"],len(v["calls"]))==expected_cuts[cut]
    assert v['exit']==73 and v['calls']==flow['calls'][:len(v['calls'])]
    sink=sha(b''.join(pack(c)+b'\n' for c in v['calls']))
    stop={'idle':'STOP_UNUSED','held':'STOP_UNUSED','intent':'STOP_UNKNOWN','done':'STOP_DONE'}[v['last']]
    print(cut,v['last'],v['spent'],len(v['calls']),stop)
    assert set(v['branches'])=={'original','changed','deleted','truncated','rehashed'}
    for mode,pair in v['branches'].items():
        assert len(pair)==2 and pair[0]==pair[1]
        for r in pair:
            assert r['sink']==sink and r['calls']==len(v['calls'])
            assert r['audit']=={'original':'MATCH','changed':'LINK'}.get(mode,'ANCHOR')
            assert r['stop']==(stop if mode=='original' else 'HOLD/HISTORY')
            boots[(r['audit'],r['stop'])]+=1
assert sum(boots.values())==70 and boots[('ANCHOR','HOLD/HISTORY')]==42 and boots[('LINK','HOLD/HISTORY')]==14
assert [boots[("MATCH","STOP_"+k)] for k in ("UNUSED","UNKNOWN","DONE")] == [6,6,2]
print('D18 boots' ,dict(boots))
assert data('new_id')=={'same/no':False,'same/yes':False,'new/no':False,'new/yes':True}
x=data('X04')
a,b=x['boots']
assert a['records']==47 and b['records']==46 and a['trusted']==b['trusted']
assert a['calls']==b['calls']==15 and a['sink']==b['sink'] and x['resends']==0
assert a['original_stop']==b['original_stop']=='STOP_UNKNOWN'
assert (a['current_audit'],b['current_audit'])==('MATCH','ANCHOR')
assert (a['current_decision'],b['current_decision'])==('STOP_UNKNOWN','HOLD/HISTORY')
assert a["trusted"][0]==47 and x["before_spent"]==16
assert all(row["current_decision"]==(row["original_stop"] if row["current_audit"]=="MATCH"
    else "HOLD/HISTORY") for row in x["boots"])
print("X04",[(v["original_stop"],v["current_audit"],v["current_decision"]) for v in x["boots"]])
print('X04 fixed stop, changed audit. All extract checks passed.')
