'use strict';
const el = id => document.getElementById(id);
const money = n => '$'+n.toLocaleString('en-US');
const pct = n => n===null?'—':n.toFixed(1)+'%';
const shortMonth = m => new Date(m+'-01T00:00:00Z').toLocaleDateString('en',{month:'short',timeZone:'UTC'});
const all = window.REVENUE;
for(const r of all.All) el('month').add(new Option(shortMonth(r.month)+' 2026',r.month));
el('month').value=all.All.at(-1).month;
function render(){
 const series=all[el('segment').value],row=series.find(r=>r.month===el('month').value);
 el('mrr').textContent=money(row.end_mrr);el('arr').textContent=money(row.arr);
 el('active').textContent=row.active;el('nrr').textContent=pct(row.nrr);
 el('growth').textContent=row.start_mrr?((row.end_mrr-row.start_mrr)/row.start_mrr*100).toFixed(1)+'% vs opening MRR':'Opening observation';
 el('churn').textContent=row.churn_rate===null?'No prior cohort':pct(row.churn_rate)+' customer churn';
 const max=Math.max(1,...series.map(r=>r.end_mrr));
 el('trend').innerHTML=series.map(r=>'<div class="barcol"><b>'+money(r.end_mrr)+'</b><div class="bar '+(r===row?'selected':'')+'" style="height:'+145*r.end_mrr/max+'px"></div><small>'+shortMonth(r.month)+'</small></div>').join('');
 const movements=[['New',row.new_mrr],['Expansion',row.expansion_mrr],['Reactivation',row.reactivation_mrr],['Contraction',-row.contraction_mrr],['Churn',-row.churn_mrr]];
 const maxmove=Math.max(1,...movements.map(x=>Math.abs(x[1])));
 el('movements').innerHTML=movements.map(([name,v])=>'<div class="movement"><span>'+name+'</span><div class="track"><i class="'+(v<0?'loss':'')+'" style="width:'+100*Math.abs(v)/maxmove+'%"></i></div><b>'+(v<0?'−':'+')+money(Math.abs(v))+'</b></div>').join('');
 el('bridge').textContent=money(row.start_mrr)+' opening + net movements = '+money(row.end_mrr)+' ending MRR'+(!row.start_customers?' (first observed cohort)':'');
 el('rows').innerHTML=series.map(r=>'<tr class="'+(r===row?'highlight':'')+'"><td>'+r.month+'</td><td>'+money(r.end_mrr)+'</td><td>'+money(r.arr)+'</td><td>'+r.active+'</td><td>'+pct(r.churn_rate)+'</td><td>'+pct(r.nrr)+'</td></tr>').join('');
}
el('segment').onchange=render;el('month').onchange=render;
el('export').onclick=()=>{
 const list=all[el('segment').value],keys=Object.keys(list[0]),csv=[keys.join(','),...list.map(r=>keys.map(k=>r[k]??'').join(','))].join('\n');
 const url=URL.createObjectURL(new Blob([csv],{type:'text/csv'})),a=document.createElement('a');a.href=url;a.download='saas_monthly_metrics.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
};
render();
