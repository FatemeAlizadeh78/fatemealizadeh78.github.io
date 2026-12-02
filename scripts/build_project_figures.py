"""Build Orbit figures from attributed aggregate course results.

Requires matplotlib and pandas. Inputs and provenance live in data/.
No model fitting, licensed workbook or network access is required.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import PercentFormatter
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
BG='#12182b'; INK='#eef2ff'; MUTED='#a6aec7'; GRID='#30364e'; GREEN='#b8f28a'; BLUE='#9eafdc'
plt.rcParams.update({'font.family':['DejaVu Sans','Arial','sans-serif'], 'svg.fonttype':'none',
                    'svg.hashsalt':'orbit-project-figures','font.size':15,'axes.labelcolor':MUTED,
                    'xtick.color':MUTED,'ytick.color':MUTED})

def base(mobile=False):
    fig,ax=plt.subplots(figsize=(3.8,4.8) if mobile else (11,4.8),facecolor=BG)
    fig.subplots_adjust(left=.20 if mobile else .09,right=.96,top=.92,bottom=.18)
    ax.set_facecolor(BG)
    ax.spines[['top','right']].set_visible(False)
    for side in ['bottom','left']:ax.spines[side].set_color(GRID)
    ax.tick_params(length=0,pad=10,labelsize=11 if mobile else 14)
    ax.grid(axis='y',color=GRID,linewidth=.7,zorder=0)
    return fig,ax

def save(fig,name):
    fig.savefig(ROOT/'assets'/name,facecolor=BG,metadata={'Date':None})
    plt.close(fig)

f=pd.read_csv(ROOT/'data/forecast-daily-profile.csv',parse_dates=['date'])
r=pd.read_csv(ROOT/'data/allocation-risk-return.csv')
for mobile in (False,True):
    suffix='-mobile' if mobile else ''
    fig,ax=base(mobile)
    ax.plot(f.date,f.observed_daily_mean,color=INK,lw=2.3,label='Observed',zorder=3)
    ax.plot(f.date,f.forecast_daily_mean,color=GREEN,lw=2.3,ls=(0,(4,2)),label='Forecast',zorder=4)
    ax.set_ylabel('People per hour · daily mean',fontsize=12 if mobile else 15,labelpad=10)
    ax.set_ylim(bottom=0)
    ax.set_xlim(f.date.iloc[0],f.date.iloc[-1])
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO,interval=3 if mobile else 2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
    ax.legend(loc='upper left',frameon=False,labelcolor=INK,ncol=2,fontsize=11 if mobile else 14,bbox_to_anchor=(0,1.15))
    save(fig,'forecast-observed'+suffix+'.svg')
    fig,ax=base(mobile)
    ax.set_xlim(0,11);ax.set_ylim(0,10)
    ax.xaxis.set_major_formatter(PercentFormatter(xmax=100,decimals=0))
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=100,decimals=0))
    ax.set_xticks([0,2,4,6,8,10]);ax.set_yticks([0,2,4,6,8,10])
    ax.set_xlabel('Annual volatility · risk',fontsize=12 if mobile else 15,labelpad=12)
    ax.set_ylabel('Annual return · arithmetic',fontsize=12 if mobile else 15,labelpad=10)
    names=['Equal weight','60/40','Markowitz\nminimum variance','Michaud\nresampling','Markowitz\nmaximum Sharpe','Black–Litterman']
    positions=[(6.6,4.75),(8.2,8.5),(.4,.55),(4.0,2.7),(.4,5.35),(4.5,7.45)] if mobile else [(8.0,4.75),(8.2,8.5),(.4,.55),(3.1,1.2),(.4,5.35),(4.5,7.45)]
    for i,(_,row) in enumerate(r.iterrows()):
        x,y=row.annual_volatility_pct,row.annual_arithmetic_return_pct
        c=GREEN if i==5 else BLUE
        ax.scatter(x,y,s=72 if mobile else 90,color=c,edgecolor=BG,linewidth=1,zorder=4)
        ax.annotate(names[i],(x,y),xytext=positions[i],textcoords='data',fontsize=11.5 if mobile else 13,
                    color=INK,ha='left',va='center',arrowprops={'arrowstyle':'-','color':MUTED,'lw':.8},zorder=5)
    save(fig,'allocation-risk-return'+suffix+'.svg')
print('Built four responsive, result-based project figures.')
