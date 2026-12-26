import json
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
from pathlib import Path
path=Path(__file__).resolve().parent
data=json.loads((path/'data/metrics.json').read_text())['All']
last=data[-1]
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.3),facecolor='#f1f5fb')
fig.suptitle('Revenue Lens | SaaS subscription performance',x=.06,ha='left',fontweight='bold',fontsize=17,color='#192a43')
a.plot([r['month'][5:] for r in data],[r['end_mrr'] for r in data],marker='o',lw=2.5,color='#3b65cc')
a.set_title('Ending MRR · July–December',loc='left',fontweight='bold',fontsize=11)
a.yaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))
moves=[last['new_mrr'],last['expansion_mrr'],last['reactivation_mrr'],-last['contraction_mrr'],-last['churn_mrr']]
b.barh(['New','Expansion','Reactivation','Contraction','Churn'],moves,color=['#27816b' if x>=0 else '#bd5266' for x in moves]);b.invert_yaxis()
b.axvline(0,color='#64758b',lw=.7)
b.set_title('December revenue movements',loc='left',fontweight='bold',fontsize=11)
b.xaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
fig.text(.06,.03,'Source: synthetic subscription snapshots · USD',fontsize=9,color='#64758b')
fig.subplots_adjust(left=.11,right=.96,top=.78,bottom=.15,wspace=.45)
fig.savefig(path/'assets/revenue-performance.png',dpi=150)
