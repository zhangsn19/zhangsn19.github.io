"""Edit swarm/papers.json and benchmarks.json, then run python3 tools/build_swarm.py."""
from pathlib import Path
from html import escape as e
import csv,json
d=Path(__file__).resolve().parents[1]/'swarm'
P,B=[json.loads((d/(k+'.json')).read_text()) for k in ('papers','benchmarks')]
assert len({x['id'] for x in P})==len(P)==len({x['citation_source'] for x in P})
assert {x['id'] for x in B} <= {x['id'] for x in P}
teams={'homogeneous':'同构','heterogeneous':'异构','both':'两种都测','unknown':'待确认','not_applicable':'不适用'}
for x in P:
 assert x['team_setting'] in teams and x['experiment_note'] and x['evidence_locator']
 for key in ['datasets','models','model_families']:
  assert len(x[key])==len(set(x[key]))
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
 ds=e(' · '.join(x['datasets']) or '未计入')
 ms=e(' · '.join(x['models']) or '未计入')
 setting=teams[x['team_setting']]
 record=f"""<details class="record"><summary><strong>{setting}</strong>　{len(x['datasets'])} 项数据或任务 · {len(x['models'])} 个模型　查看依据</summary><dl><dt>数据 / 任务</dt><dd>{ds}</dd><dt>评测模型</dt><dd>{ms}</dd><dt>组队依据</dt><dd>{e(x['experiment_note'])} <a href="{x['evidence_url']}">原文 · {e(x['evidence_locator'])} ↗</a></dd></dl></details>"""
 papers+=f"""<article id="p-{i}"><div><small>{x['month']}　{e(x['topic'])}　·　{e(x['first_author'])}{extra}</small><h3><a href="{x['url']}">{e(x['title'])}</a></h3><div class="units">{e(' · '.join(x['affiliations']))}</div><small><a href="https://arxiv.org/pdf/{i}">arXiv:{i} ↗</a></small>{record}</div><a class="count" href="{x['citation_source']}" title="OpenAlex 引用记录">{x['citations']}<small> 被引 ↗</small></a></article>\n"""
for x in B:
 i=x['id']
 experiments+=f"""<tr id="b-{i}"><td><a href="{x['source']}">{e(x['name'])} ↗</a><br><a href="#p-{i}"><small>论文信息 ↑</small></a></td>"""
 for k,label in zip(('environment','dataset','settings','metrics'),('环境','数据','设置','指标')):
  experiments+=f'<td data-label="{label}">{e(x[k])}</td>'
 experiments+='</tr>\n'
s=Path(__file__).with_name('swarm.tmpl').read_text()
for k,v in dict(teams=json.dumps(teams,ensure_ascii=False),dataset_options=options(v for x in P for v in x['datasets']),model_options=options(v for x in P for v in x['models']),family_options=options(v for x in P for v in x['model_families']),team_options=''.join(f'<option value="{k}">{v}</option>' for k,v in teams.items()),date=dates.pop(),papers=papers,experiments=experiments,data=json.dumps(P,ensure_ascii=False).replace('<','\\u003c'),topics=options(x['topic'] for x in P),orgs=options(a for x in P for a in x['affiliations']),months=options(x['month'] for x in P),n=len(P),b=len(B)).items():
 s=s.replace('@@'+k+'@@',str(v))
assert '@@' not in s
(d/'index.html').write_text(s)
