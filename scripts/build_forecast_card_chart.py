"""Readable card figure from published aggregate model-selection results.

Run with Python and matplotlib. No licensed input data or model rerun required.
Source: time-series-forecasting/results/reported_model_comparison.csv.
"""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((ROOT/'data/forecast-card-validation.csv').open()))
values=[float(r['mean_mae']) for r in rows]
plt.rcParams.update({'font.family':['DejaVu Sans','Arial','sans-serif'],'svg.fonttype':'none','svg.hashsalt':'forecast-card'})
fig,ax=plt.subplots(figsize=(8,5.4),facecolor='#f8fafc')
fig.subplots_adjust(left=.37,right=.92,top=.76,bottom=.18)
ax.set_facecolor('#f8fafc')
ax.barh(range(len(rows)),values,height=.54,color=['#385b79']+['#b4c3d0']*4,zorder=3)
ax.set_yticks(range(len(rows)),[r['label'] for r in rows],fontsize=14,color='#233446')
ax.invert_yaxis();ax.set_xlim(0,35)
ax.set_xticks([0,10,20,30]);ax.tick_params(axis='x',labelsize=12,colors='#546577',length=0,pad=8)
ax.tick_params(axis='y',length=0,pad=12)
ax.grid(axis='x',color='#dfe6ec',linewidth=.8,zorder=0)
for spine in ax.spines.values():spine.set_visible(False)
for i,value in enumerate(values):ax.text(value+.6,i,f'{value:.2f}',va='center',fontsize=14,fontweight='bold',color='#233446')
fig.text(.055,.91,'Which models forecast more accurately?',fontsize=19,fontweight='bold',color='#233446')
fig.text(.055,.835,'Mean absolute error · lower is better',fontsize=14,color='#546577')
fig.text(.055,.055,'Five best ML models · two model-selection folds',fontsize=12,color='#546577')
fig.savefig(ROOT/'assets/forecast-model-comparison.svg',metadata={'Date':None},facecolor=fig.get_facecolor())
plt.close(fig)
