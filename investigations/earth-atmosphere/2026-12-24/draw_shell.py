"""Draw the static-shell comparison in the current directory. Requires matplotlib and numpy."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge,Arc
from matplotlib.font_manager import FontProperties as FP
folder=Path('/usr/share/fonts/truetype/artifacts/inter')
normal=FP(fname=folder/'Inter_400Regular.ttf') if (folder/'Inter_400Regular.ttf').is_file() else FP(family='DejaVu Sans')
bold=FP(fname=folder/'Inter_700Bold.ttf') if (folder/'Inter_700Bold.ttf').is_file() else FP(family='DejaVu Sans',weight='bold')
ink='#122E3B'; slate='#465E67'; light='#BBCBCB'; teal='#006D70'; pale='#E2F2EF'; orange='#B8431B'; tan='#FCEADF'
mpl.rcParams['mathtext.fontset']='dejavusans'
fig=plt.figure(figsize=(12,8.0),dpi=175,facecolor='#FAFBF8')
def label(x,y,s,size,col=ink,b=False,ha='left'):
    fig.text(x,y,s,fontproperties=bold if b else normal,fontsize=size,color=col,ha=ha,va='center')
label(.055,.928,'When does the clock angle match the curve’s tilt?',24,ink,True)
label(.055,.858,'A static, hollow spherical shell with radius R equal to twice its Schwarzschild radius.',14,slate)
ax=fig.add_axes([.067,.185,.868,.62])
ax.set(xlim=(-.05,4.05),ylim=(-.175,1.777))
ax.set_aspect('equal',adjustable='box')
ax.axis('off')
def at(x,y,s,size=13,col=ink,b=False,ha='left'):
    ax.text(x,y,s,ha=ha,va='center',fontproperties=bold if b else normal,fontsize=size,color=col)
x=np.linspace(1,4,1024)
z=np.sqrt(2*x-1)-1
z0=np.sqrt(3)-1
ax.axvspan(0,1,ymin=.088,ymax=.998,color=pale,lw=0)
ax.plot([1,1],[0,1.763],c=teal,ls=(0,(3,3)),lw=1.5)
ax.plot([0,4],[0,0],c=light,lw=1.1)
for i in range(5):
    y=0 if i<=1 else np.sqrt(2*i-1)-1.
    if i>1: ax.plot([i,i],[0,y],c=light,ls=(0,(2,3)),lw=1,zorder=-1)
    ax.plot([i,i],[0,-.035],c=slate,lw=1.)
    at(i,-.125,['Center','R','2R','3R','4R'][i],12.8,slate,i in (1,2),ha='center')
ax.plot([0,1],[0,0],color=teal,lw=3.6,solid_capstyle='round')
ax.plot(x,z,color=ink,lw=3.0,solid_capstyle='round')
at(.07,1.55,'Inside',16,teal,True)
at(.07,1.29,'Clock angle',12.5,slate)
at(.07,1.09,'45°',19.5,teal,True)
at(.07,.76,'Spatial tilt',12.5,slate)
at(.07,.56,'0°',19.5,teal,True)
at(.07,.22,'Flat interior',11.7,teal)
at(1.065,1.665,'Shell',11.5,teal,True)
at(1.85,1.49,'Outside, at 2R',16,ink,True,ha='center')
at(1.85,1.29,'Both angles are 30°',13,slate,ha='center')
ax.plot([2,3.05],[z0,z0],lw=1.4,ls=(0,(3,3)),color=orange)
ax.plot([1.64,3.095],[z0-.36/np.sqrt(3),z0+1.095/np.sqrt(3)],lw=1.9,c=orange,zorder=4)
ax.add_patch(Wedge((2,z0),.445,0,30,facecolor=tan,edgecolor='none',zorder=1))
ax.add_patch(Arc((2,z0),.89,.89,theta1=0,theta2=30,edgecolor=orange,lw=1.8,zorder=5))
ax.scatter([2],[z0],color=orange,ec='#FAFBF8',linewidth=1.3,s=85,zorder=6)
at(2.62,.872,'30°',14,orange,True,'center')
at(2.68,1.278,'Tangent',11.8,orange,False,'center')
at(3.51,.47,'Spatial profile',12.5,ink,True,'center')
ax.annotate('',xy=(3.55,np.sqrt(6.10)-1-.043),xytext=(3.55,.57),arrowprops=dict(arrowstyle='->',color=slate,lw=1.15))
label(.055,.107,'The clock angle compares a stationary clock with one at infinity. The tilt is measured',13.1,slate)
label(.055,.061,'on a radial cut at constant Schwarzschild time. The diagram’s height is a drawing coordinate.',13.1,slate)
fig.savefig('shell-rebuilt.png',dpi=175)
