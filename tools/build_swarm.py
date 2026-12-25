"""Edit swarm/{benchmarks,papers}.json, then run python3 tools/build_swarm.py."""
import json,csv
from pathlib import Path
from html import escape as e
d=Path(__file__).resolve().parents[1]/'swarm'
P,B=[json.loads((d/(x+'.json')).read_text()) for x in ('papers','benchmarks')]
for rows in P,B:assert len(set(x['id'] for x in rows))==len(rows)
with (d/'benchmarks.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(B[0]));w.writeheader();w.writerows(B)
base='https://zhangsn19.github.io/swarm/'
meta=json.dumps(dict(name='Agent Swarms & Multi-Agent Coordination Benchmarks',url=base,description='群体智能与多智能体协作评测，按环境、数据、实验设置与指标对照。',creator={'@type':'Person','name':'Shuning Zhang'},distribution=[{'@type':'DataDownload','encodingFormat':'application/json','contentUrl':base+'benchmarks.json'}],**{'@context':'https://schema.org','@type':'Dataset'}),ensure_ascii=False)
def options(items):
 return ''.join('<option>'+e(t)+'</option>' for t in sorted(set(items)))
s="""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>群体智能与多智能体协作评测 | Agent Swarms & Multi-Agent Benchmarks · Shuning Zhang</title>
<meta name="description" content="群体智能、组织智能与 Agent Swarm 论文索引。比较 Multi-Agent Coordination Benchmarks 的环境、数据集、通信设置、预算与指标。">
<link rel="canonical" href="https://zhangsn19.github.io/swarm/"><link rel="alternate" type="application/json" href="benchmarks.json"><script type="application/ld+json">"""+meta+"""</script>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:1240px;padding:0 4vw 5rem;font:16px/1.68 system-ui,sans-serif;color:#182e3c}a{color:#185b91;text-decoration:none}a:hover{text-decoration:underline}nav,.controls,header{display:flex;align-items:center;gap:16px;flex-wrap:wrap}nav{border-bottom:1px solid #ccd8df;padding:18px 0}nav a:first-child{margin-right:auto;color:inherit;font-weight:700}header{justify-content:space-between;padding:42px 0 20px}h1,h2,p{margin:0 0 12px}h1{font-size:clamp(30px,4vw,48px);line-height:1.28;letter-spacing:-.04em}h2{margin-top:40px;font-size:25px}small,output,.note{font-size:14px;color:#536875}strong,summary{color:#006c63}summary{cursor:pointer}aside{padding:20px 24px;background:#f0f7f6;border-left:3px solid #178179}aside p:last-child{margin:0}svg{width:175px}input,select{font:inherit;color:inherit;background:white;border:1px solid #b7c8d0;border-radius:6px;padding:8px;min-width:0;max-width:100%}input{flex:1;min-width:180px}.controls{margin:18px 0;gap:10px}table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:14px}td,th{text-align:left;vertical-align:top;padding:14px 10px;border-bottom:1px solid #dae3e8;overflow-wrap:anywhere}tr{scroll-margin-top:62px}th{background:#173949;color:white;position:sticky;top:0}tr:target,article:target,tr:hover{background:#f3f8fa}article{padding:12px 0;border-top:1px solid #dbe4ea;overflow-wrap:anywhere}article a{font-weight:600}article small,td small{display:block}td:first-child a{font-weight:650}td:first-child small a{font-weight:400}article small{margin-top:3px}[hidden]{display:none!important}
@media(max-width:780px){svg{display:none}nav{font-size:14px;gap:10px}header{padding:25px 0 10px}table,tbody,tr,td{display:block;width:100%}thead{display:none}tr{border-top:2px solid #1f5767;padding:10px 0}td{padding:5px 0;border:0}td:first-child{font-size:18px}td[data-label]:before{content:attr(data-label);display:block;font-weight:bold;color:#006c63}aside{padding:14px}input{flex-basis:100%}}
</style></head><body><nav><a href="/">Shuning Zhang</a><a href="#benchmarks">评测对照</a><a href="#papers">论文索引</a><a href="#data">数据</a></nav>
<header><div><strong>AGENT SWARMS　/　COLLECTIVE INTELLIGENCE</strong><h1>群体智能与多智能体协作</h1>
"""+f'<small>2026.12.25 更新　 ·　 {len(B)} 项评测　 ·　 {len(P):,} 篇论文　 ·　 张书宁</small></div>'+"""
<svg viewBox="0 0 180 112" aria-hidden="true"><path stroke="#8db8bb" fill="none" d="M8 52 52 9 92 46 142 16 171 60 126 102 92 46 47 91 8 52 92 46 171 60M52 9 47 91 126 102 142 16"/><g fill="#137c74"><circle cx="8" cy="52" r="6"/><circle cx="52" cy="9" r="8"/><circle cx="92" cy="46" r="11" fill="#153f5b"/><circle cx="142" cy="16" r="6"/><circle cx="171" cy="60" r="7"/><circle cx="126" cy="102" r="8"/><circle cx="47" cy="91" r="6"/></g></svg></header>
<aside><p><strong>八个智能体比一个强，多少收益来自协作？</strong></p>
<p>在 <a href="#b-bespoke">Bespoke MAC Bench</a> 里，先用八人通信组得分减去八人无协调组得分，估计协调增益。再用无协调组减去单人得分，估计增加人手的收益。各组都有 4 小时，八人组可用的总工时是单人的 8 倍。要判断 token 效率，还需要比较相同总 token 预算下的结果。</p>
<details><summary>从个体到组织，先读这几篇</summary>
<p><a href="https://mp.weixin.qq.com/s/lvuYHT8TRRHfrMZShxxOtg">Swarm it! 从个体智能到组织智能</a> 提出 token 效率与规模扩展的问题。微信正文需验证，此处仅据分享摘录。</p>
<p><a href="https://arxiv.org/abs/2611.09798">Parallel Agent Teams</a> 把固定人数分给多个小队，比较独立采样、单个大队和并行小队。<a href="https://arxiv.org/abs/2612.10221">Full Visibility</a> 在一道 ALE-Bench 优化题上改变 32 个编程智能体的可见网络，发现全员可见时更早集中到同一程序谱系。这一观察的任务范围很窄。</p>
<p><a href="https://arxiv.org/abs/2612.31265">Decentralized Agent Swarms</a> 分开研究通信、工作区和成果整合。<a href="https://arxiv.org/abs/2612.31967">Organizational AGI</a> 进一步讨论如何跨会话保留角色、记忆与规则，并将组织自主程度与运行保障分开评价。它提出的是概念框架。</p></details></aside>
<h2 id="benchmarks">评测对照 <small>Multi-agent benchmarks</small></h2>
<p>同名的 MAC-Bench 有三项。分别看<a href="#b-bespoke">长程协调</a>、<a href="#b-2611.01728">任务依赖</a>和<a href="#b-2606.07805">流程合规</a>。点击名称查看原文。</p>
<p class="note">根据项目报告或论文摘要整理。规模沿用原文单位，模板、实例、回合和轨迹分别记数。未列细节表示本页尚未核实。不同任务的分数不直接排名。</p>
<div class="controls" id="bc"><input type="search" aria-label="搜索评测" placeholder="搜索名称、环境、数据或指标"><select aria-label="评测类别"><option value="">全部场景</option>"""+options(x['category'] for x in B)+"""</select><output></output></div>
<table><thead><tr><th>评测 / Source</th><th>环境 / Environment</th><th>数据 / Dataset</th><th>设置 / Settings</th><th>指标 / Metrics</th></tr></thead><tbody>"""
for x in sorted(B,key=lambda r:list(dict.fromkeys(x['category'] for x in B)).index(r['category'])):
 i=x['id'];cat=x['category']
 res=' · <a href="'+x['resources']+'">资源</a>' if 'resources' in x else ''
 s+=f'<tr id="b-{i}" data-tag="{cat}"><td><a href="{x["source"]}">{e(x["name"])}</a><small>{cat} · <a href="#b-{i}">{i}</a>{res}</small></td>'
 for key,label in zip(('environment','dataset','settings','metrics'),('环境','数据','设置','指标')):
  val=e(x[key])
  if len(val)>100:val='<details><summary>'+('12 项任务' if key=='dataset' else '三组对照与例外')+'</summary>'+val+'</details>'
  s+=f'<td data-label="{label}">{val}</td>'
 s+='</tr>\n'
s+='''</tbody></table><details><summary>复现实验时还应记录什么？</summary>记录模型版本、运行框架、任务划分和随机种子。逐组列出人数、可见信息、写入权限、通信拓扑、停止条件、实际输入与输出 token、总费用和墙钟时间。区分单人、独立采样择优、禁用消息和完整协作。关闭聊天后仍能通过文件传递信息时，应注明共享状态。用相同实例配对，报告重复次数和不确定性。</details>
<h2 id="data">开放数据</h2><a href="benchmarks.csv">评测 CSV</a>　<a href="benchmarks.json">评测 JSON</a>　<a href="papers.json">论文 JSON</a>
<h2 id="papers">论文索引 <small>Research index</small></h2>
<p class="note">检索 <a href="https://arxiv.org/list/cs.MA/2026-12?show=2000">arXiv cs.MA</a> 2026 年各月目录，并用 Agent Swarm、Collective Intelligence、Multi-Agent Collaboration 等题名词跨分类补充。范围截至 2612.31967，按 arXiv 编号去重、倒序展示。月份来自编号，作者仅显示首位。主题由标题关键词自动分配，包含相关应用和邻近领域，未逐篇审阅。</p>
<div class="controls" id="pc"><input type="search" placeholder="搜索英文题名、首位作者或 arXiv 编号" aria-label="搜索论文"><select aria-label="论文主题"><option value="">全部主题</option>'''+options(x['topic'] for x in P)+'''</select><select aria-label="月份"><option value="">全部月份</option>'''+options(x['month'] for x in P)+'''</select><output></output></div><section>'''
for x in P:
 s+=f"""<article data-tag="{x['topic']}" data-month="{x['month']}" id="p-{x['id']}"><a href="{x['url']}">{e(x['title'])}</a><small>{x['month']} · {e(x['first_author'])} · {x['topic']} · arXiv:{x['id']}</small></article>\n"""
s+='''</section><a href="#">返回顶部 ↑</a><script>
function bind(id,sel){
 const bar=document.getElementById(id),[q,t,m]=bar.querySelectorAll('input,select'),items=[...document.querySelectorAll(sel)].map(el=>[el,el.textContent.toLowerCase()])
 function update(){let n=0;const words=q.value.toLowerCase().trim().split(/\\s+/)
 for(const [el,text] of items){el.hidden=!!((t.value&&el.dataset.tag!==t.value)||(m&&m.value&&el.dataset.month!==m.value)||!words.every(x=>text.includes(x)));if(!el.hidden)n++}
 bar.querySelector('output').value=n+' / '+items.length}
 bar.oninput=update;update()
 window.addEventListener('hashchange',()=>{const el=document.getElementById(location.hash.slice(1));if(el?.hidden&&el.matches(sel)){q.value=t.value='';if(m)m.value='';update();el.scrollIntoView()}})
}
bind('bc','tbody tr');bind('pc','article')
</script></body></html>'''
(d/'index.html').write_text(s)
