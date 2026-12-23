// 页面切换、智能体演示、北京地图、数据块、ArcGIS 规则，语言切换在 lang.js
{
const $=i=>document.getElementById(i),NS='http://www.w3.org/2000/svg';
const zh=()=>document.documentElement.lang.startsWith('zh'),L=(a,b)=>zh()?a:b;
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const T=['home','projects','research','experience','skills'],PJ=['agents','shared','trajectory','rollout','bikes','arcgis','data'],V=[...T,...PJ];
let cur='home';
function route(){const h=location.hash.slice(1);cur=V.includes(h)?h:'home';
 V.forEach(v=>$('v-'+v).hidden=v!==cur);
 document.querySelectorAll('.nav-link').forEach(a=>a.getAttribute('href')==='#'+(PJ.includes(cur)?'projects':cur)?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 names();document.querySelector('.nav-link[aria-current]')?.scrollIntoView({block:'nearest',inline:'nearest'});const s=!V.includes(h)&&h&&$(h);s?s.scrollIntoView():scrollTo(0,0)}
const label=v=>$('v-'+v).dataset[zh()?'zh':'en'];
function names(){document.title=label(cur);const p=PJ.includes(cur),G=p?PJ:T,n=G[G.indexOf(cur)+1];
 $('next').innerHTML=(cur==='home'?'<span></span>':p?`<a href="#projects">${L('← 全部项目','← All projects')}</a>`:`<a href="#home">${L('← 主页','← Home')}</a>`)+(n?`<a href="#${n}">${L('下一页：','Next: ')}${esc(label(n))} →</a>`:'')}

// 智能体演示：虚构示例
const A=[
 {n:['有相似案例','Similar case exists'],q:['测试能否新建、修改并删除一个开关柜','Test creating, editing and deleting a switchgear unit'],
  s:[['理解需求','Understand','对象：开关柜。操作：新建、修改、删除','Object: switchgear. Actions: create, edit, delete'],['规划步骤','Plan','4 步：新建 → 修改属性 → 删除 → 确认已删除','4 steps: create → edit attribute → delete → confirm removal'],['检索模板','Retrieve','找到高度相似的历史模板，直接复用',"Finds a close past template and reuses it",1],['生成脚本','Draft','{ "action": "create", "object": "switchgear" }','{ "action": "create", "object": "switchgear" }',0,1],['校验','Check','字段齐全、顺序正确，可以导出','All fields present, order correct, ready to export']]},
 {n:['无相似案例','Unseen request'],q:['测试把一段电缆拆成两段后，连接关系是否保留','Test whether connections survive when a cable is split in two'],
  s:[['理解需求','Understand','对象：电缆。操作：拆分、检查连接','Object: cable. Actions: split, check connections'],['规划步骤','Plan','3 步：选中 → 拆分 → 检查两端连接','3 steps: select → split → check both ends'],['检索模板','Retrieve','相似度低于阈值，不套用模板','Similarity is below the threshold, so no template is forced'],['微调模型','Fine-tuned model','逐步补全缺少的步骤','Fills in the missing steps one at a time',1],['校验','Check','结构正确；标记为“模型生成”，提醒重点查看','Structure is valid; marked as model-generated for closer review']]},
 {n:['脚本有错误','Script has an error'],q:['测试修改变压器的额定容量','Test changing the rated capacity of a transformer'],
  s:[['理解需求','Understand','对象：变压器。操作：修改属性','Object: transformer. Action: edit attribute'],['生成脚本','Draft','{ "action": "update", "object": "transformer" }','{ "action": "update", "object": "transformer" }',0,1],['校验','Check','发现缺少必填字段 "attribute"','Required field "attribute" is missing'],['自动修复','Repair','补上 "attribute": "rated_capacity"','Adds "attribute": "rated_capacity"',1],['再次校验','Check again','通过，可以导出','Passes, ready to export']]},
 {n:['需求不明确','Ambiguous request'],q:['测试站点里的设备','Test the equipment in the station'],
  s:[['理解需求','Understand','对象不明确，操作也没有说明','The object is unclear and no action is given'],['反馈','Ask back','列出可能的方向','Lists the options'],['人工选择','Person decides','A 新建设备　B 修改属性　C 检查连接','A create equipment   B edit attributes   C check connections',1],['规划步骤','Plan','按选择的方向继续','Continues with the chosen option']]}];
let ag=0;
function agent(){$('agc').innerHTML=A.map((a,i)=>`<button type="button" aria-pressed="${i===ag}" data-i="${i}">${L(...a.n)}</button>`).join('');
 $('agq').textContent=L('“'+A[ag].q[0]+'”','“'+A[ag].q[1]+'”');
 $('agt').innerHTML=A[ag].s.map(s=>`<li class="${s[4]?'hit':''}"><b>${L(s[0],s[1])}</b>${s[5]?'<code>':'<span>'}${esc(L(s[2],s[3]))}${s[5]?'</code>':'</span>'}</li>`).join('')}
$('agc').addEventListener('click',e=>{const i=e.target.dataset.i;if(i!==undefined){ag=+i;agent();$('agc').children[ag].focus()}});

// 北京地图。均值来自 北京轨迹_hex.py
const M=[439.3,425.8,401.8,370.2,332.1,289.6,243.4,194.8,147.8],B=[50,150,300,450,600];
const bin=v=>{let i=0;while(i<5&&v>=B[i])i++;return i};
const P=[['天安门','Tiananmen',543,438],['中关村','Zhongguancun',325,172],['望京','Wangjing',742,131],['丰台站','Fengtai station',268,643]];
let H=[],hp=[],hs=-1;
function beijing(){const r=+$('rel').value-1,d=(M[r]/M[4]-1)*100;
 $('rel').setAttribute('aria-valuetext',(r+1)*10+'%');
 $('hexp').textContent=(r+1)*10+'%';
 $('hexs').textContent=L(`可靠性要求。可达医疗资源平均 ${M[r].toFixed(1)} 分`,`reliability. Mean score of reachable care: ${M[r].toFixed(1)}`)+(r===4?L('。拖动滑块可调整。','. Move the slider to compare.'):L(`，比 50% 可靠性时${d<0?'少':'多'} ${Math.abs(d).toFixed(0)}%。`,`, ${Math.abs(d).toFixed(0)}% ${d<0?'less':'more'} than at 50%.`));
 hp.forEach((p,i)=>p.style.fill=`var(--q${bin(H[i].v[r])})`);
 $('tip2').hidden=true;if(hs>=0)hp[hs].classList.remove('on');hs=-1;
 $('key2').innerHTML=['< 50','50–149','150–299','300–449','450–599','≥ 600'].map((t,i)=>`<span><i style="background:var(--q${i})"></i>${t}</span>`).join('');
 $('svg2').querySelectorAll('text').forEach((x,i)=>x.textContent=L(P[i][0],P[i][1]))}
$('rel').addEventListener('input',beijing);
function hover(e){const i=hp.indexOf(e.target);if(hs>=0)hp[hs].classList.remove('on');hs=i;const t=$('tip2');if(i<0){t.hidden=true;return}
 hp[i].classList.add('on');$('svg2').insertBefore(hp[i],$('svg2').querySelector('.ov'));
 t.textContent=L('可达医疗资源 ','Reachable care ')+H[i].v[+$('rel').value-1];t.hidden=false;
 const b=$('map2').getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top;t.style.left=Math.max(4,Math.min(x+12,b.width-t.offsetWidth-4))+'px';t.style.top=(y>54?y-44:y+18)+'px'}
$('svg2').addEventListener('pointermove',hover);$('svg2').addEventListener('click',hover);$('svg2').addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')hover({target:null})});
P.forEach(c=>{const x=document.createElementNS(NS,'text');x.setAttribute('x',c[2]);x.setAttribute('y',c[3]);x.setAttribute('font-size',30);$('svg2').append(x)});
function ring(){const R=[['10% 可靠性','10% reliability',454.404,.398],['50% 可靠性','50% reliability',345.764,.386],['90% 可靠性','90% reliability',159.78,.306]];
 $('ring').innerHTML=`<div class="tw">${[[L('平均可达医疗资源','Mean reachable care'),2,460,v=>Math.round(v),'q3'],[L('基尼系数（越小越平均）','Gini coefficient (lower is more equal)'),3,.42,v=>v.toFixed(3),'loss']].map(m=>`<div><b>${m[0]}</b>${R.map(r=>`<div class="row" style="grid-template-columns:6.6em minmax(0,1fr)"><span>${L(r[0],r[1])}</span><div class="bar"><i style="--c:var(--${m[4]});width:${r[m[1]]/m[2]*100}%"></i><span>${m[3](r[m[1]])}</span></div></div>`).join('')}</div>`).join('')}</div>`}

// 论文一：几率比 = exp(系数)，区间 = exp(系数 ± 1.96 标准误)，TBS 101204 表 A1、A2
function odds(){const R=[['共享电动摩托，平时使用','Shared moped, regular use',1.66,.46],['共享电动摩托，备用','Shared moped, as backup',1.55,.54],['共享单车，平时使用','Shared bicycle, regular use',-.17,.6],['共享单车，备用','Shared bicycle, as backup',-.12,.35]];
 const x=b=>(b/Math.LN2+2)/6*100;// 对数轴 0.25–16
 $('or').innerHTML=R.map(r=>{const a=r[2]-1.96*r[3],b=r[2]+1.96*r[3],c=a>0?'loss':'soft';return `<div class="fr"><span>${L(r[0],r[1])}</span><div class="ft"><em style="left:${x(0)}%"></em><i style="--c:var(--${c});left:${x(a)}%;width:${x(b)-x(a)}%"></i><u style="--c:var(--${c});left:${x(r[2])}%"></u></div><b>${Math.exp(r[2]).toFixed(1)}</b></div>`}).join('')+`<div class="fr ax"><span></span><div class="ft">${[.25,1,4,16].map(v=>`<s style="left:${x(Math.log(v))}%">${v}</s>`).join('')}</div><b></b></div>`}
// 数据块示意：7 天 × 19 个时段 × 280 个站
function cube(){let s='';const w=22,h=30,x0=40,y0=150;
 for(let k=5;k>=1;k--)s+=`<rect x="${x0+k*24}" y="${y0-k*20}" width="${19*w}" height="${7*h}" fill="var(--q${Math.max(1,5-k)})" stroke="var(--bg)" stroke-width="3"/>`;
 for(let d=0;d<7;d++)for(let t=0;t<19;t++)s+=`<rect x="${x0+t*w}" y="${y0+d*h}" width="${w-2}" height="${h-2}" fill="var(--brick)" opacity="${d%2?.82:1}"/>`;
 s+=`<text x="${x0+19*w/2}" y="${y0+7*h+34}" text-anchor="middle">${L('19 个时段（5:00–23:00）','19 hours (5:00–23:00)')}</text><text x="26" y="${y0+3.5*h}" text-anchor="middle" transform="rotate(-90 26 ${y0+3.5*h})">${L('7 天','7 days')}</text><text x="${x0+19*w+126}" y="${y0+3*h}">${L('280 个站','280 stations')}</text>`;
 $('cube').innerHTML=s;$('cube').setAttribute('viewBox','0 40 740 370')}

// ArcGIS 规则：与 standalone_policy.py 一致
const OK=['analysis.','management.','conversion.','cartography.','sa.','ddd.','stats.','ca.','intelligence.'],NO=['management.delete','management.deletefeatures','management.deleterows','management.deletefield','management.deleteidentical','management.truncatetable'];
function judge(t){t=t.trim().toLowerCase();if(!t)return'other';let al=[t],dot=t;
 if(t.includes('.')){const i=t.indexOf('.');al.push(t.slice(i+1)+'_'+t.slice(0,i))}else if(t.includes('_')){const i=t.lastIndexOf('_');dot=t.slice(i+1)+'.'+t.slice(0,i);al.push(dot)}else dot='';
 return al.some(a=>NO.includes(a))?'blocked':OK.some(p=>dot.startsWith(p))?'ok':'other'}
function gis(){const r=judge($('gp').value),v=$('gpv');v.className='verdict'+(r==='ok'?' ok':'');
 v.innerHTML=r==='ok'?`<b>${L('允许','Allowed')}</b>${L('属于白名单类别，在独立进程中运行。','In an allowed family. Runs in a separate process.')}`:r==='blocked'?`<b>${L('拒绝','Blocked')}</b>${L('会删除或清空数据，直接禁止。','It deletes or empties data, so it is refused.')}`:`<b>${L('拒绝','Refused')}</b>${L('不在白名单类别中。','Not in an allowed tool family.')}`;
 $('gpx').innerHTML=['management.Delete','Delete_management','analysis.Buffer','management.Project','server.Publish'].map(x=>`<button type="button" aria-pressed="${x===$('gp').value}">${x}</button>`).join('');
 const st=[[L('AI 助手','AI assistant'),L('请求运行 ','Asks to run ')+esc($('gp').value||'…')],[L('安全规则','Safety rules'),r==='ok'?L('通过','Passed'):L('已拦截','Blocked'),r!=='ok'],['ArcGIS Pro',r==='ok'?L('执行，返回结果文件','Runs and returns the output file'):L('不会收到请求','Never receives the request')]];
 $('gpt').innerHTML=st.map(s=>`<li class="${s[2]?'hit':''}"><b>${s[0]}</b><span>${s[1]}</span></li>`).join('')}
$('gp').addEventListener('input',gis);$('gpx').addEventListener('click',e=>{if(e.target.tagName==='BUTTON'){$('gp').value=e.target.textContent;gis()}});

// 轨迹推演：closure.json 来自 轨迹世界模型/网页数据
let RC=null,rp=[],rmode=0,step=0,rsel=-1;
const RM=[['变化','Change'],['平时','Normal'],['封闭后','After closure']],RL=[['国贸桥','Guomao Bridge',392,94,'start'],['东大桥','Dongdaqiao',442,-54,'end'],['工人体育场','Workers’ Stadium',399,-54,'end'],['建国门外','Jianguomenwai',180,-54,'end']];
const RB=[-50,-20,20,50,100],RK=['l3','l1','m0','g1','g2','g3'],AB=[100,200,300,450,600],bk=(v,b)=>{let i=0;while(i<b.length&&v>=b[i])i++;return i};
function rollout(){const m=rmode;
 $('rm').innerHTML=RM.map((t,i)=>`<button type="button" aria-pressed="${i===m}" data-i="${i}">${L(t[0],t[1])}</button>`).join('');
 $('rs').textContent=[L('蓝色的地方车变多，黄色的地方车变少，黑色是封闭区。','Blue areas get more cars, yellow areas fewer. Black is closed.'),L('平时，车流集中在三环和主干道沿线。','Normally, flow follows the ring road and main streets.'),L('封闭后，车流主要转到北侧和西侧。','After the closure, cars move mainly to the north and west.')][m];
 $('key3').innerHTML=(m?['< 100','100–199','200–299','300–449','450–599','≥ 600'].map((t,i)=>['q'+i,t]):['< −50','−50 / −20','±20','20 / 49','50 / 99','≥ 100'].map((t,i)=>[RK[i],t])).map(k=>`<span><i style="background:var(--${k[0]})"></i>${k[1]}</span>`).join('');
 $('stp').innerHTML=[1,2,3,4,5].map((n,i)=>`<button type="button" aria-pressed="${i===step}">${n}</button>`).join('');
 $('tip3').hidden=true;if(rsel>=0&&rp[rsel])rp[rsel].classList.remove('on');rsel=-1;
 if(!RC)return;
 $('mdl').innerHTML=RC.models.map((r,i)=>`<div class="row" style="grid-template-columns:9em minmax(0,1fr)"><b>${L(r[0],r[1])}</b><div class="bar"><i style="--c:var(--${i<2?'soft':'gain'});width:${r[2][step]*100}%"></i><span>${(Math.round(r[2][step]*1000+.001)/10).toFixed(1)}%</span></div></div>`).join('');
 rp.forEach((p,i)=>{const v=RC.m[H[i].z]||[0,0];p.classList.toggle('n',!m&&bk(v[1]-v[0],RB)===2&&!RC.closed.includes(H[i].z));p.style.fill=m!==1&&RC.closed.includes(H[i].z)?'#000':m?`var(--q${bk(v[m-1],AB)})`:`var(--${RK[bk(v[1]-v[0],RB)]})`});
 $('svg3').querySelectorAll('text').forEach((x,i)=>x.textContent=L(RL[i][0],RL[i][1]))}
$('rm').addEventListener('click',e=>{const i=e.target.dataset.i;if(i!==undefined){rmode=+i;rollout();$('rm').children[i].focus()}});
$('stp').addEventListener('click',e=>{const i=[...$('stp').children].indexOf(e.target);if(i>=0){step=i;rollout();$('stp').children[i].focus()}});
function rhover(e){const i=rp.indexOf(e.target),t=$('tip3');if(rsel>=0)rp[rsel].classList.remove('on');rsel=i;if(i<0){t.hidden=true;return}
 rp[i].classList.add('on');$('svg3').insertBefore(rp[i],$('svg3').querySelector('.ov'));const v=RC.m[H[i].z]||[0,0];
 t.textContent=L('平时 ','Normal ')+v[0]+L('，封闭后 ',', after ')+v[1];t.hidden=false;
 const b=$('map3').getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top;t.style.left=Math.max(4,Math.min(x+12,b.width-t.offsetWidth-4))+'px';t.style.top=(y>54?y-44:y+18)+'px'}
$('svg3').addEventListener('pointermove',rhover);$('svg3').addEventListener('click',rhover);$('svg3').addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')rhover({target:null})});
function rmap(){const c={};H.forEach(r=>{const n=r.d.match(/-?\d+/g).map(Number);let x=0,y=0;for(let i=0;i<n.length;i+=2){x+=n[i];y+=n[i+1]}c[r.z]=[x*2/n.length,y*2/n.length]});
 const q=c[392];$('svg3').setAttribute('viewBox',`${q[0]-240} ${q[1]-190} 440 380`);
 rp=H.map(r=>add($('svg3'),r.d));RL.forEach(l=>{const x=document.createElementNS(NS,'text');x.setAttribute('x',c[l[2]][0]+l[3]);x.style.textAnchor=l[4];x.setAttribute('y',c[l[2]][1]+5);x.setAttribute('font-size',14);x.style.strokeWidth='3.5px';const g=document.createElementNS(NS,'path'),[X,Y]=c[l[2]],e=l[3]<0?6:-6;g.setAttribute('class','ld');g.setAttribute('d',`M${X} ${Y}H${X+l[3]+e/1.5}`);const o=document.createElementNS(NS,'circle');o.setAttribute('class','ld');o.setAttribute('cx',X);o.setAttribute('cy',Y);o.setAttribute('r',3);$('svg3').append(g,o,x)})}

function all(){names();agent();beijing();ring();odds();rollout();cube();gis()}
$('lang').addEventListener('click',all);// lang.js 先切换语言
addEventListener('hashchange',route);all();route();
const add=(svg,d,fill,before)=>{const p=document.createElementNS(NS,'path');p.setAttribute('d',d);p.setAttribute('fill-rule','evenodd');if(fill)p.style.fill=fill;svg.insertBefore(p,before||svg.querySelector('.ov'));return p};
const get=u=>fetch(u).then(r=>{if(!r.ok)throw r.status;return r.json()});
// OSM 底图：水面、绿地在数据下面，道路在上面。数据脚本/底图_*.py 生成
const base=(u,ids)=>get(u).then(o=>ids.forEach(id=>{const put=(q,ks)=>{const g=$(id).querySelector(q);g.innerHTML=ks.filter(k=>o[k]).map(k=>`<path class="o-${k}" fill-rule="evenodd" d="${o[k]}"/>`).join('');if(o.k>1)g.setAttribute('transform',`scale(${1/o.k})`)};put('.bm',['g','w','r']);put('.ov',['s','p','h'])})).catch(()=>{});
base('osm_bj.json',['svg2']);base('osm_gm.json',['svg3']);
get('hex.json').then(z=>{H=z;hp=z.map(r=>add($('svg2'),r.d));beijing();return get('closure.json')}).then(c=>{RC=c;c.m=Object.fromEntries(c.cells.map(r=>[r[0],[r[1],r[2]]]));rmap();rollout()})
.catch(()=>{const t=$(H.length?'tip3':'tip2');t.textContent=L('地图数据没有加载成功，请刷新页面。','The map data did not load. Please refresh.');t.style.cssText='left:16px;top:16px';t.hidden=false});
}
