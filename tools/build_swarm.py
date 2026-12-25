"""Edit swarm/papers.json and benchmarks.json, then run python3 tools/build_swarm.py."""
from pathlib import Path
from html import escape as e
import csv,json
d=Path(__file__).resolve().parents[1]/'swarm'
P,B=[json.loads((d/(k+'.json')).read_text()) for k in ('papers','benchmarks')]
assert len({x['id'] for x in P})==len(P)==len({x['citation_source'] for x in P})
assert {x['id'] for x in B} <= {x['id'] for x in P}
dates={x['citation_date'] for x in P}
assert len(dates)==1
for k,rows in [('papers',P),('benchmarks',B)]:
 with (d/(k+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader()
  for row in rows:w.writerow({k:' | '.join(v) if isinstance(v,list) else v for k,v in row.items()})
def options(items):
 return ''.join('<option>'+e(v)+'</option>' for v in sorted(set(items)))
papers=experiments=''
for x in P:
 i=x['id']
 extra=f' · <a href="#b-{i}">实验设置 ↓</a>' if any(y['id']==i for y in B) else ''
 papers+=f"""<article id="p-{i}"><div><small>{x['month']}　{e(x['topic'])}　·　{e(x['first_author'])}{extra}</small><h3><a href="{x['url']}">{e(x['title'])}</a></h3><div class="units">{e(' · '.join(x['affiliations']))}</div><small><a href="https://arxiv.org/pdf/{i}">arXiv:{i} ↗</a></small></div><a class="count" href="{x['citation_source']}" title="OpenAlex 引用记录">{x['citations']}<small> 被引 ↗</small></a></article>\n"""
for x in B:
 i=x['id']
 experiments+=f"""<tr id="b-{i}"><td><a href="{x['source']}">{e(x['name'])} ↗</a><br><a href="#p-{i}"><small>论文信息 ↑</small></a></td>"""
 for k,label in zip(('environment','dataset','settings','metrics'),('环境','数据','设置','指标')):
  experiments+=f'<td data-label="{label}">{e(x[k])}</td>'
 experiments+='</tr>\n'
s=Path(__file__).with_name('swarm.tmpl').read_text()
for k,v in dict(date=dates.pop(),papers=papers,experiments=experiments,data=json.dumps(P,ensure_ascii=False).replace('<','\\u003c'),topics=options(x['topic'] for x in P),orgs=options(a for x in P for a in x['affiliations']),months=options(x['month'] for x in P),n=len(P),b=len(B)).items():
 s=s.replace('@@'+k+'@@',str(v))
assert '@@' not in s
(d/'index.html').write_text(s)
